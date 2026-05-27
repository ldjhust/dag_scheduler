import heapq

from typing import List

from cluster import Cluster
from dag import get_ready_nodes
from models import DAG, QueueItem
from policy.base import BasePolicy


class Simulator:

    def __init__(
        self,
        dags: List[DAG],
        cluster: Cluster,
        policy: BasePolicy,
    ):
        self.dags = dags
        self.cluster = cluster
        self.policy = policy

        self.current_time = 0

        self.ready_queue = []

        self.running_nodes = []

    # =========================
    # initialization
    # =========================

    def initialize_ready_queue(self):

        for dag in self.dags:

            ready_nodes = get_ready_nodes(dag)

            for node in ready_nodes:

                priority = self.policy.calculate_priority(
                    dag,
                    node,
                )

                heapq.heappush(
                    self.ready_queue,
                    QueueItem(
                        priority,
                        node,
                        dag.dag_id,
                    )
                )

    # =========================
    # schedule
    # =========================

    def schedule(self):

        temp_queue = []

        while self.ready_queue:

            item = heapq.heappop(self.ready_queue)

            node = item.node

            if self.cluster.can_allocate(node):

                self.cluster.allocate(node)

                node.status = "RUNNING"

                node.start_time = self.current_time

                node.remaining_time = node.duration

                self.running_nodes.append(node)

            else:
                temp_queue.append(item)

        for item in temp_queue:
            heapq.heappush(self.ready_queue, item)

    # =========================
    # time forward
    # =========================

    def advance_time(self):

        self.current_time += 1

        finished_nodes = []

        for node in self.running_nodes:

            node.remaining_time -= 1

            if node.remaining_time == 0:
                finished_nodes.append(node)

        for node in finished_nodes:

            node.status = "FINISHED"

            node.end_time = self.current_time

            self.cluster.release(node)

            self.running_nodes.remove(node)

    # =========================
    # update ready queue
    # =========================

    def update_ready_queue(self):

        for dag in self.dags:

            ready_nodes = get_ready_nodes(dag)

            for node in ready_nodes:

                priority = self.policy.calculate_priority(
                    dag,
                    node,
                )

                heapq.heappush(
                    self.ready_queue,
                    QueueItem(
                        priority,
                        node,
                        dag.dag_id,
                    )
                )

    # =========================
    # status
    # =========================

    def all_finished(self):

        return all(dag.is_finished() for dag in self.dags)

    # =========================
    # run
    # =========================

    def run(self):

        self.initialize_ready_queue()

        while not self.all_finished():

            self.schedule()

            self.advance_time()

            self.update_ready_queue()

        return self.generate_result()

    # =========================
    # result
    # =========================

    def generate_result(self):

        result = {
            "total_time": self.current_time,
            "dags": {}
        }

        for dag in self.dags:

            result["dags"][dag.dag_id] = {}

            for node in dag.nodes.values():

                result["dags"][dag.dag_id][node.node_id] = {
                    "status": node.status,
                    "start_time": node.start_time,
                    "end_time": node.end_time,
                    "gpu": node.gpu,
                    "cpu": node.cpu,
                    "memory": node.memory,
                    "duration": node.duration,
                }

        return result
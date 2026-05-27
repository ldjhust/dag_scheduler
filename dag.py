from typing import List

from models import DAG, Node


def dependencies_finished(dag: DAG, node: Node) -> bool:

    for dep in node.dependencies:

        if dag.nodes[dep].status != "FINISHED":
            return False

    return True


def get_ready_nodes(dag: DAG) -> List[Node]:

    ready_nodes = []

    for node in dag.nodes.values():

        if node.status != "PENDING":
            continue

        if dependencies_finished(dag, node):

            node.status = "READY"

            ready_nodes.append(node)

    return ready_nodes
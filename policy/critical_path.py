from models import DAG, Node
from policy.base import BasePolicy


class CriticalPathPolicy(BasePolicy):

    """
    最优调度目标5：
    关键路径尽快完成

    与 Makespan 的区别：

    - Makespan:
      更关注全局吞吐

    - CriticalPath:
      更关注 DAG 主干推进
    """

    def calculate_priority(
        self,
        dag: DAG,
        node: Node,
    ):

        critical_score = self.calculate_critical_score(
            dag,
            node,
        )

        return (
            -critical_score,
            -node.duration,
        )

    def calculate_critical_score(
        self,
        dag: DAG,
        node: Node,
    ):

        visited = {}

        def dfs(current_node_id):

            if current_node_id in visited:
                return visited[current_node_id]

            current_node = dag.nodes[current_node_id]

            children = []

            for n in dag.nodes.values():

                if current_node_id in n.dependencies:
                    children.append(n.node_id)

            if not children:

                visited[current_node_id] = (
                    current_node.duration
                )

                return visited[current_node_id]

            max_depth = max(
                dfs(child_id)
                for child_id in children
            )

            visited[current_node_id] = (
                current_node.duration
                + max_depth
            )

            return visited[current_node_id]

        return dfs(node.node_id)
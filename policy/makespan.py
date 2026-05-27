from models import DAG, Node
from policy.base import BasePolicy


class MakespanPolicy(BasePolicy):

    """
    最优调度目标1：
    所有 DAG 总完成时间最短

    核心策略：
    1. 关键路径优先
    2. 长耗时任务优先
    3. 大 GPU 任务优先
    """

    def calculate_priority(
        self,
        dag: DAG,
        node: Node,
    ) -> int:

        critical_score = self.calculate_critical_score(
            dag,
            node,
        )

        duration_score = node.duration

        gpu_score = node.gpu

        """
        heapq:
        smaller value => higher priority

        所以使用负值：
        越大优先级越高
        """

        return (
            -critical_score,
            -duration_score,
            -gpu_score,
        )

    # =========================
    # critical path score
    # =========================

    def calculate_critical_score(
        self,
        dag: DAG,
        node: Node,
    ) -> int:

        """
        简化版 Critical Path Score

        含义：
        当前节点后面还有多少路径深度

        分数越高：
        越接近 DAG 主干
        """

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
                visited[current_node_id] = current_node.duration
                return current_node.duration

            max_child_depth = max(
                dfs(child_id)
                for child_id in children
            )

            visited[current_node_id] = (
                current_node.duration
                + max_child_depth
            )

            return visited[current_node_id]

        return dfs(node.node_id)
from models import DAG, Node
from policy.base import BasePolicy


class AvgLatencyPolicy(BasePolicy):

    """
    最优调度目标4：
    所有任务节点平均耗时最短

    核心策略：
    1. 短任务优先
    2. 小 GPU 优先
    3. 小资源优先
    """

    def calculate_priority(
        self,
        dag: DAG,
        node: Node,
    ):

        total_resource = (
            node.gpu * 100
            + node.cpu * 10
            + node.memory
        )

        return (
            node.duration,
            total_resource,
        )
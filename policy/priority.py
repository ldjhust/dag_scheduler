from models import DAG, Node
from policy.base import BasePolicy


class PriorityPolicy(BasePolicy):

    """
    最优调度目标3：
    高优先级 DAG 更早完成

    核心策略：
    1. DAG priority 优先
    2. 长任务优先
    3. 大 GPU 优先
    """

    def calculate_priority(
        self,
        dag: DAG,
        node: Node,
    ):

        return (
            -dag.priority,
            -node.duration,
            -node.gpu,
        )
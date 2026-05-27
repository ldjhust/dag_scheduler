from models import DAG, Node
from policy.base import BasePolicy


class FragmentationPolicy(BasePolicy):

    """
    最优调度目标6：
    减少资源碎片

    核心策略：
    1. 大 GPU 优先
    2. 大资源任务优先
    3. 尽量保持连续 GPU 可用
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
            -node.gpu,
            -total_resource,
            -node.duration,
        )
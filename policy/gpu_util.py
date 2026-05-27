from models import DAG, Node
from policy.base import BasePolicy


class GPUUtilizationPolicy(BasePolicy):

    """
    最优调度目标2：
    GPU 利用率最高

    核心策略：
    1. GPU 任务优先
    2. 大 GPU 任务优先
    3. 长 GPU 任务优先
    4. 尽量填满 GPU
    """

    def calculate_priority(
        self,
        dag: DAG,
        node: Node,
    ):

        gpu_score = node.gpu

        duration_score = node.duration

        cpu_score = node.cpu

        """
        heapq:
        smaller => higher priority
        """

        return (
            -gpu_score,
            -duration_score,
            -cpu_score,
        )
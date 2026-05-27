from models import Node


class Cluster:

    def __init__(
        self,
        total_gpu: int,
        total_cpu: int,
        total_memory: int,
    ):
        self.total_gpu = total_gpu
        self.total_cpu = total_cpu
        self.total_memory = total_memory

        self.used_gpu = 0
        self.used_cpu = 0
        self.used_memory = 0

    def can_allocate(self, node: Node) -> bool:

        return (
            self.used_gpu + node.gpu <= self.total_gpu
            and self.used_cpu + node.cpu <= self.total_cpu
            and self.used_memory + node.memory <= self.total_memory
        )

    def allocate(self, node: Node):

        self.used_gpu += node.gpu
        self.used_cpu += node.cpu
        self.used_memory += node.memory

    def release(self, node: Node):

        self.used_gpu -= node.gpu
        self.used_cpu -= node.cpu
        self.used_memory -= node.memory

    def current_usage(self):

        return {
            "gpu": self.used_gpu,
            "cpu": self.used_cpu,
            "memory": self.used_memory,
        }

    def current_free(self):

        return {
            "gpu": self.total_gpu - self.used_gpu,
            "cpu": self.total_cpu - self.used_cpu,
            "memory": self.total_memory - self.used_memory,
        }
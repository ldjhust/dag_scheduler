from cluster import Cluster


"""
统一 Benchmark 集群资源

设计目标：

1. GPU 不充裕
2. CPU 相对充裕
3. Memory 中等
4. 能制造资源竞争
"""

cluster = Cluster(
    total_gpu=8,
    total_cpu=64,
    total_memory=256,
)
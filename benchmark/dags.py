from models import DAG, Node


# =========================================================
# DAG-1
# 长关键路径 + 大 GPU
# 用于：
# - Makespan
# - Critical Path
# - GPU Utilization
# =========================================================

dag1 = DAG(
    dag_id="dag-critical-large",
    priority=2,
    nodes={

        "A": Node(
            node_id="A",
            gpu=2,
            cpu=8,
            memory=32,
            duration=5,
        ),

        "B": Node(
            node_id="B",
            gpu=4,
            cpu=16,
            memory=64,
            duration=12,
            dependencies=["A"],
        ),

        "C": Node(
            node_id="C",
            gpu=1,
            cpu=4,
            memory=16,
            duration=3,
            dependencies=["A"],
        ),

        "D": Node(
            node_id="D",
            gpu=4,
            cpu=16,
            memory=64,
            duration=10,
            dependencies=["B"],
        ),

        "E": Node(
            node_id="E",
            gpu=1,
            cpu=4,
            memory=16,
            duration=2,
            dependencies=["C"],
        ),

        "F": Node(
            node_id="F",
            gpu=2,
            cpu=8,
            memory=32,
            duration=6,
            dependencies=["D", "E"],
        ),
    }
)


# =========================================================
# DAG-2
# 高优 DAG
# 用于：
# - Priority Policy
# =========================================================

dag2 = DAG(
    dag_id="dag-high-priority",
    priority=10,
    nodes={

        "G": Node(
            node_id="G",
            gpu=2,
            cpu=8,
            memory=32,
            duration=4,
        ),

        "H": Node(
            node_id="H",
            gpu=2,
            cpu=8,
            memory=32,
            duration=5,
            dependencies=["G"],
        ),

        "I": Node(
            node_id="I",
            gpu=1,
            cpu=4,
            memory=16,
            duration=2,
            dependencies=["H"],
        ),
    }
)


# =========================================================
# DAG-3
# 大量小短任务
# 用于：
# - Avg Latency
# =========================================================

dag3 = DAG(
    dag_id="dag-short-jobs",
    priority=1,
    nodes={

        "J": Node(
            node_id="J",
            gpu=1,
            cpu=2,
            memory=8,
            duration=2,
        ),

        "K": Node(
            node_id="K",
            gpu=1,
            cpu=2,
            memory=8,
            duration=2,
        ),

        "L": Node(
            node_id="L",
            gpu=1,
            cpu=2,
            memory=8,
            duration=1,
        ),

        "M": Node(
            node_id="M",
            gpu=1,
            cpu=2,
            memory=8,
            duration=1,
        ),

        "N": Node(
            node_id="N",
            gpu=1,
            cpu=2,
            memory=8,
            duration=2,
        ),
    }
)


# =========================================================
# DAG-4
# GPU 碎片场景
# 用于：
# - Fragmentation Policy
# =========================================================

dag4 = DAG(
    dag_id="dag-fragmentation",
    priority=3,
    nodes={

        "O": Node(
            node_id="O",
            gpu=3,
            cpu=12,
            memory=48,
            duration=8,
        ),

        "P": Node(
            node_id="P",
            gpu=1,
            cpu=4,
            memory=16,
            duration=3,
        ),

        "Q": Node(
            node_id="Q",
            gpu=2,
            cpu=8,
            memory=32,
            duration=5,
        ),

        "R": Node(
            node_id="R",
            gpu=3,
            cpu=12,
            memory=48,
            duration=7,
            dependencies=["O"],
        ),
    }
)


dags = [
    dag1,
    dag2,
    dag3,
    dag4,
]
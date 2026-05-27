from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class Node:
    node_id: str

    gpu: int
    cpu: int
    memory: int

    duration: int

    dependencies: List[str] = field(default_factory=list)

    # runtime status
    status: str = "PENDING"
    # PENDING / READY / RUNNING / FINISHED

    start_time: Optional[int] = None
    end_time: Optional[int] = None
    remaining_time: Optional[int] = None


@dataclass
class DAG:
    dag_id: str

    priority: int

    nodes: Dict[str, Node]

    def is_finished(self) -> bool:
        return all(
            node.status == "FINISHED"
            for node in self.nodes.values()
        )


@dataclass(order=True)
class QueueItem:
    priority: int

    node: Node = field(compare=False)

    dag_id: str = field(compare=False)
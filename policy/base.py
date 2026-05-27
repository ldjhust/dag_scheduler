from abc import ABC, abstractmethod

from models import DAG, Node


class BasePolicy(ABC):

    @abstractmethod
    def calculate_priority(
        self,
        dag: DAG,
        node: Node,
    ) -> int:
        """
        Smaller value => higher priority
        """
        pass
"""Network class for grapHing."""
from node import Node
from nodelist import Nodelist
import numpy as np

class Network:
    """Network class for grapHing."""
    def __init__(self, nodeList):
        """Create a Network instance."""
        assert type(nodeList) == Nodelist
        self._nodeList = nodeList
        
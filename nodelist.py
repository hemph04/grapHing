"""Nodelist class for grapHing."""
from node import Node

class Nodelist:
    """Nodelist class."""
    
    def __init__(self):
        """Creates a Nodelist instance."""
        
        self._lon = list()
        self._don = dict()
        self._IDcount = 0
        
        
        
    def addNode(self, node):
        """Add node to nodelist.
        
        node -- node. (Node).
        """
        assert type(node) == Node
        
        if node.getID() in self._don: raise ValueError("ID already exists!")
        
        self._lon.append(node)
        self._don[self._IDcount] = node
        self_IDcount += 1
    
    
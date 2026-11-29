"""Nodelist class for grapHing."""


class Nodelist:
    """Nodelist class.
    
    OBS: 0-indexed!
    """
    
    class Node:
        """Node class."""
    
        def __init__(self, ID):
            """Create a Node instance.
            
            ID -- id number, use nodelist.getNextID to get accurate ID. (int). 
            """
            self._ID = ID
        
        def getID(self):
            """Return ID."""
            return self._ID
    
    class Link:
        """Link class."""
        
        def __init__(self, start, end):
            """Create a Link instance.
            
            start, end -- start and end ID number. (int).
            """
            self._start = start
            self._end = end
            
        
        def getNodeIDs(self):
            """Return tuple (start, end)"""
            return (self._start, self._end)
    
    def __init__(self):
        """Creates a Nodelist instance."""
        
        self._lon = list() # list of nodes.
        self._lol = list() # list of links.
        self._nextID = 0
        
    def addNode(self):
        """Add node to nodelist."""
        self._lon.append(self.Node(self._nextID))
        self._nextID += 1
    
    def addLink(self, start, end):
        """Add link between node start, and node end.
        
        start, end -- start and end ID of nodes. (int))
        
        OBS: nodes at start, end have to exist!
        """
        if not (0 <= start < len(self)): raise IndexError("start-value out of range!")
        if not (0 <= end < len(self)): raise IndexError("end-value out of range!")
        self._lol.append(self.Link(start, end))
    
    def getNextID(self):
        """Return nextID."""
        return self._nextID
    
    def __len__(self):
        """Return amount of nodes."""
        return len(self._lon)
        
    def __iter__(self):
        """Return iterator over list of nodes."""
        return iter(self._lon)
    
    def getLinks(self):
        """Return list of links."""
        return self._lol

"""Node class for grapHing."""


class Node:
    """Node class for grapHing."""
    
    def __init__(self, ID, links):
        """Create a Node instance.
        
        ID -- id number, use nodelist.getNextID to get accurate ID. (int). 
        links -- list of ID:s which the node links to. (list[int]).
        """
        self._ID = ID
        self._links = links
    
    def getID(self):
        """Return ID."""
        return self._ID
    
    def getLinks(self):
        """Return Links."""
        return self._links
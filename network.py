"""Network class for grapHing."""
from nodelist import Nodelist
import numpy as np
from matplotlib import pyplot as plt
from scipy.sparse.linalg import eigsh # Maybe implement self made later.

# TODO: Resolve overlapping nodes.
# TODO: Resolve issues with disconnected parts. (i.e. multiple 0 eigenvalues)

class Network:
    """Network class for grapHing."""
    def __init__(self, nodeList):
        """Create a Network instance."""
        assert type(nodeList) == Nodelist
       
        self._nodeList = nodeList

        self._size = len(nodeList)
        self._A = np.zeros((self._size, self._size))

        # Create A properly.
        for link in nodeList.getLinks():
            s, e = link.getNodeIDs()
            self._A[s, e] = 1
            self._A[e, s] = 1
        
        # Create D.
        self._D = np.diag(np.sum(self._A, axis=1))
        
        # Create L.
        self._L = self._D - self._A
        
        # Get coords from Fiedler.
        eigenvalues, eigenvectors = eigsh(self._L, k=3, sigma=1e-5, which='LM')
        idx = np.argsort(eigenvalues)
        self._networkCoords = eigenvectors[:, idx[1:3]]
        
        
        
        
        
    
    def show(self):
        """Use pyplot to display the graph."""
        plt.figure()
        for link in self._nodeList.getLinks():
            s, e = link.getNodeIDs()
            plt.plot(
                     self._networkCoords[[s, e], 0], 
                     self._networkCoords[[s, e], 1], 
                     color="red", 
                     zorder = 1
                     )
        
        plt.scatter(
                    self._networkCoords[:, 0], 
                    self._networkCoords[:, 1], 
                    color="blue", 
                    zorder=2
                    )
        plt.show()
    
    def __str__(self):
        """Return adjacency matrix as string."""
        return str(self._A)
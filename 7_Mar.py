from sklearn.neighbors import NearestNeighbors
import numpy as np
data = np.array([
    [1, 0, 0], 
    [1, 1, 0],  
    [0, 1, 1],  
    [1, 0, 1]   
])

model = NearestNeighbors(n_neighbors=2)
model.fit(data)

new_user = np.array([[1, 0, 0]])

distance, index = model.kneighbors(new_user)
print("Recommended movie index:", index)
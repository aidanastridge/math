#Imports

import pandas as pd
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor
from scipy.io import loadmat

# Load

NBrain = loadmat("data/brain_networks/NBrain.mat")
TBrain = loadmat("data/brain_networks/TBrain.mat")
DBrain = loadmat("data/brain_networks/DBrain.mat")

# Drop MATLAB Metadata 

for 
data = {
    k: v.squeeze()
    for k, v in mat.items()
    if not k.startswith("__") and v.ndim <= 2 and min(v.shape) == 1
}

df = pd.DataFrame(data)
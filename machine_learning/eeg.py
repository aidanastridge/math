#Imports

import pandas as pd
import numpy as np
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor
from scipy.io import loadmat

# Load

datasets = {
    'NBrain': loadmat("data/brain_networks/NBrain.mat"),
    'TBrain': loadmat("data/brain_networks/TBrain.mat"),
    'DBrain': loadmat("data/brain_networks/DBrain.mat")
}

for name, data in datasets.items():
    cleaned = {
        k: np.atleast_1d(v.squeeze())
        for k, v in data.items()
        if not k.startswith("__") and v.ndim <= 2 and min(v.shape) == 1
    }
    datasets[name] = pd.DataFrame(cleaned)
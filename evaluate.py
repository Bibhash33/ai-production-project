from sklearn.metrics import mean_squared_error
import numpy as np
import joblib
from logger import logger

model = joblib.load("model\model.pkl")

x_test = np.array([[5],[4]])
y_true = [10,12]

y_pred = model.predict(x_test)
mse = mean_squared_error(y_true,y_pred)

print("Model error: ",mse)
logger.error(f"Model error: {mse}")
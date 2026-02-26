import joblib
from sklearn.linear_model import LinearRegression
import numpy as np
from logger import logger

try:
    x = np.array([[1],[2],[3],[4]])
    y = np.array([2,4,6,8])

    model = LinearRegression()
    model.fit(x,y)

    joblib.dump(model, "model/model.pkl")

except Exception as e:
    logger.error(f"Training failed due to {e}")

print("Model saved sucessfully")
logger.info("Model saved sucessfully")
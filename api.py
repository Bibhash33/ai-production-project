from fastapi import FastAPI
import numpy as np
import joblib
from pydantic import BaseModel
import datetime
import uvicorn
import os

app = FastAPI()
model = joblib.load("model/model.pkl")

def auto_alert(Prediction):
    if Prediction > 8:
        with open("alert.txt", 'a') as f:
            f.write(f"High value detected: {datetime.datetime.now()}\n")

class InputData(BaseModel):
    value: float

@app.post("/predict")
def predict(data: InputData):
    result = model.predict([[data.value]])
    auto_alert(float(result[0]))
    return {"Prediction": float(result[0])}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    uvicorn.run(app, host="0.0.0.0", port=port)
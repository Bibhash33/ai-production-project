async function predict(value) {
    const response = await fetch("http://127.0.0.1:8000/predict",
        {
            method: "POST",
            headers: {"Content-Type":"application/json"},
            body: JSON.stringify({value: value})
        }
    );
    const data = await response.json()
    console.log("Prediction: ",data.Prediction);
}
predict(5);
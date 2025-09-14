from fastapi import FastAPI
import pandas as pd
import joblib
import gradio as gr
import os

app = FastAPI()

if os.path.exists("fraud_model.pkl"):
    model = joblib.load("fraud_model.pkl")
else:
    model = None

@app.post("/predict")
def predict(transaction: dict):
    if model is None:
        return {"error": "Modèle non entraîné"}
    df = pd.DataFrame([transaction])
    pred = model.predict(df)
    return {"prediction": int(pred[0])}

def gradio_predict(*args):
    import pandas as pd
    if model is None:
        return "Modèle non entraîné"
    columns = [f"V{i}" for i in range(1,29)] + ["Time","Amount"]
    data = dict(zip(columns, args))
    return int(model.predict(pd.DataFrame([data]))[0])

inputs = [gr.Number() for _ in range(30)]
demo = gr.Interface(fn=gradio_predict, inputs=inputs, outputs="label")
demo.launch(server_name="0.0.0.0", server_port=7860)

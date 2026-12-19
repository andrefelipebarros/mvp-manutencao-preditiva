"""API Flask que serve o modelo de manutenção preditiva e o front-end."""
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, request

from schema import to_model_row

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "model.joblib"
FRONTEND_DIR = BASE_DIR.parent / "frontend"

app = Flask(__name__, static_folder=str(FRONTEND_DIR), static_url_path="")
model = joblib.load(MODEL_PATH)


@app.get("/")
def index():
    """Entrega a página principal."""
    return app.send_static_file("index.html")


@app.post("/api/predict")
def predict():
    """Recebe as leituras da máquina e devolve a classe prevista."""
    try:
        row = to_model_row(request.get_json(silent=True))
    except ValueError as error:
        return jsonify(error=str(error)), 400

    prediction = int(model.predict(pd.DataFrame([row]))[0])
    label = "Risco de falha" if prediction else "Sem falha prevista"
    return jsonify(prediction=prediction, label=label)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)

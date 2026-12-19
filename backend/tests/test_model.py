"""Barreira de qualidade: impede a implantação de um modelo abaixo do mínimo."""
from pathlib import Path

import pandas as pd
import pytest
from sklearn.metrics import f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split

from app import model
from schema import NUMERIC_FIELDS

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "ai4i2020.csv"
FEATURES = ["Type"] + [column for column, _, _ in NUMERIC_FIELDS.values()]

# Recall: falha não detectada para a produção.
# Precisão: alarme falso gera inspeção desnecessária.
# F1: equilíbrio entre os dois. A acurácia fica de fora (classes desbalanceadas).
THRESHOLDS = {
    "recall": (recall_score, 0.65),
    "precision": (precision_score, 0.70),
    "f1": (f1_score, 0.70),
}


@pytest.fixture(scope="module")
def holdout():
    """Recria o mesmo conjunto de teste usado no notebook."""
    data = pd.read_csv(DATA_PATH, encoding="utf-8-sig")
    target = data["Machine failure"]
    _, features, _, expected = train_test_split(
        data[FEATURES], target, test_size=0.2, stratify=target, random_state=42
    )
    return features, expected


@pytest.mark.parametrize("name", THRESHOLDS)
def test_model_meets_minimum_performance(holdout, name):
    features, expected = holdout
    metric, minimum = THRESHOLDS[name]
    score = metric(expected, model.predict(features))
    assert score >= minimum, f"{name} = {score:.3f}, mínimo exigido {minimum}"

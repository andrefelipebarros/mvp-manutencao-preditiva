# Manutenção Preditiva

MVP de Engenharia de Software para Sistemas Inteligentes (PUC-Rio): um modelo que prevê, a partir das leituras de uma fresadora, se haverá falha.

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/andrefelipebarros/mvp-manutencao-preditiva/blob/main/notebook/manutencao_preditiva.ipynb)

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `notebook/` | Treino, comparação e exportação do modelo |
| `backend/` | API Flask, modelo embarcado e testes PyTest |
| `frontend/` | Página em HTML, CSS e JavaScript |
| `data/` | Dataset AI4I 2020 |

## Como executar

Requer Python 3.12 ou superior.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
python backend/app.py
```

Acesse http://127.0.0.1:5000.

## Testes

```bash
pytest backend/tests
```

O modelo precisa atingir, no conjunto de teste: recall >= 0,65, precisão >= 0,70 e F1 >= 0,70. Para avaliar um novo modelo, substitua `backend/model/model.joblib` e rode os testes antes de implantar.

## Resultado

Árvore de decisão: F1 0,78, precisão 0,82 e recall 0,74 no teste.

## Dados

[AI4I 2020 Predictive Maintenance Dataset](https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset), UCI Machine Learning Repository, licença CC BY 4.0.

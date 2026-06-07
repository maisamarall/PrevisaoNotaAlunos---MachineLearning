# 📚 Sistema de Previsão de Nota Final de Alunos

Aplicação desenvolvida em Streamlit para prever a nota final de alunos utilizando Machine Learning.

## Tecnologias Utilizadas

* Python
* Streamlit
* Pandas
* NumPy
* Scikit-Learn
* Joblib

## Estrutura do Projeto

```
PrevisaoNotas/
│
├── data/
│   └── student-mat.csv
│
├── model/
│   ├── gradient_boosting_model.joblib
│   ├── minmax_scaler.joblib
│   └── model_features.joblib
│
├── notebook/
│   └── https://colab.research.google.com/drive/1O0CbqqZ-NW7NNv5HcfEWoEgwOHI7vbkt?usp=sharing
│
├── reports/
│   └── DESAFIO 10 – Previsão de Notas de Alu... (PDF)
│
├── app.py
├── requirements.txt
└── runtime.txt
```

## Como Executar Localmente

1. Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
```

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Execute a aplicação:

```bash
streamlit run app.py
```

4. Link da aplicação:
https://previsao-notas.streamlit.app/

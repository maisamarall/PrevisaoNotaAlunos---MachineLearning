# 📚 Previsão de Notas de Alunos com Machine Learning

## 👥 Integrantes

| Nome            | RA      |
| --------------- | ------- |
| Jênie Danielle  | 1993310 |
| Maisa Amaral    | 1997058 |
| Simone Siqueira | 2001915 |

---

# 📖 Descrição do Problema

O desempenho acadêmico dos estudantes é influenciado por diversos fatores relacionados ao contexto familiar, hábitos de estudo, características pessoais e histórico escolar.

Prever o desempenho final de um aluno pode auxiliar instituições de ensino na identificação precoce de estudantes com dificuldades acadêmicas, permitindo intervenções mais eficazes.

Este projeto utiliza técnicas de Machine Learning para prever a nota final dos alunos (G3) com base em informações acadêmicas, familiares e comportamentais.

---

# 🎯 Objetivo do Projeto

Desenvolver um modelo preditivo capaz de estimar a nota final de estudantes utilizando dados históricos e características pessoais.

Além do modelo de Machine Learning, foi desenvolvida uma aplicação web utilizando Streamlit para permitir que usuários realizem previsões de forma simples e interativa.

---

# 📊 Dataset Utilizado

Foi utilizado o conjunto de dados **Student Performance Dataset**, contendo informações acadêmicas e socioeconômicas de estudantes.

O dataset inclui variáveis como:

* Idade;
* Sexo;
* Escola;
* Endereço;
* Tamanho da família;
* Escolaridade dos pais;
* Tempo de estudo;
* Tempo de deslocamento até a escola;
* Número de reprovações;
* Faltas;
* Relacionamento familiar;
* Consumo de álcool;
* Atividades extracurriculares;
* Acesso à internet;
* Interesse em ensino superior;
* Notas anteriores (G1 e G2).

### Variável Alvo

**G3 (Nota Final do Aluno)**

---

# 🤖 Tipo de Problema de Machine Learning

O projeto aborda um problema de:

**Aprendizado Supervisionado - Regressão**

O objetivo é prever um valor numérico contínuo correspondente à nota final do estudante.

---

# 🔬 Metodologia

## 1. Análise Exploratória dos Dados (EDA)

Foram realizadas análises exploratórias para compreender o comportamento dos dados:

* Distribuição das notas finais;
* Comparação de desempenho entre grupos;
* Análise do impacto do consumo de álcool;
* Avaliação de correlações;
* Identificação de outliers;
* Análise das variáveis mais relevantes para a previsão.

### Principais Descobertas

* G1 e G2 apresentaram forte correlação positiva com G3;
* Faltas e reprovações possuem correlação negativa com o desempenho;
* Maior consumo de álcool está associado a menores notas;
* Escolaridade da mãe apresentou relevância na previsão da nota final.

---

## 2. Pré-processamento dos Dados

As seguintes etapas foram aplicadas:

### Limpeza dos Dados

Foram removidos registros com:

```python
G3 = 0
```

Esses registros representam alunos que abandonaram o curso ou não realizaram a avaliação final.

Após a limpeza, o conjunto ficou com:

```text
357 registros válidos
```

### Transformação das Variáveis

* Label Encoding para variáveis binárias;
* One-Hot Encoding para variáveis categóricas.

### Normalização

Foi utilizado:

```python
MinMaxScaler()
```

para normalizar os atributos em uma escala entre 0 e 1.

### Divisão dos Dados

| Conjunto  | Percentual |
| --------- | ---------- |
| Treino    | 60%        |
| Validação | 20%        |
| Teste     | 20%        |

### Validação Cruzada

Foi utilizada:

```python
K-Fold Cross Validation (k = 5)
```

para aumentar a robustez da avaliação dos modelos.

---

# 🧠 Modelos Treinados

Foram avaliados três algoritmos de regressão:

## Regressão Linear

| Métrica | Valor  |
| ------- | ------ |
| MAE     | 0.7239 |
| MSE     | 0.9096 |
| RMSE    | 0.9537 |
| R²      | 0.9056 |
| MAPE    | 7.29%  |

---

## Regressão Ridge

| Métrica | Valor  |
| ------- | ------ |
| MAE     | 0.7388 |
| MSE     | 0.9184 |
| RMSE    | 0.9583 |
| R²      | 0.9047 |
| MAPE    | 7.51%  |

---

## Gradient Boosting Regressor

| Métrica | Valor  |
| ------- | ------ |
| MAE     | 0.7041 |
| MSE     | 0.8551 |
| RMSE    | 0.9247 |
| R²      | 0.9112 |
| MAPE    | 7.27%  |

---

# 🏆 Modelo Final Escolhido

O modelo selecionado foi:

```python
GradientBoostingRegressor
```

### Motivos da Escolha

* Melhor valor de R²;
* Menor erro absoluto médio;
* Melhor capacidade de capturar relações não lineares;
* Melhor desempenho geral entre os modelos avaliados.

---

# 📈 Métricas de Avaliação

As métricas utilizadas foram:

* MAE (Mean Absolute Error)
* MSE (Mean Squared Error)
* RMSE (Root Mean Squared Error)
* R² (Coeficiente de Determinação)
* MAPE (Mean Absolute Percentage Error)

---

# 🚀 Principais Resultados

O modelo final apresentou:

| Métrica | Resultado |
| ------- | --------- |
| R²      | 0.9112    |
| MAE     | 0.7041    |
| RMSE    | 0.9247    |
| MAPE    | 7.27%     |

### Variáveis Mais Importantes

* G1 (Nota do 1º período)
* G2 (Nota do 2º período)
* failures (Reprovações)
* Medu (Escolaridade da mãe)

O modelo foi capaz de explicar aproximadamente **91,12% da variabilidade das notas finais dos alunos**.

---

# 📁 Estrutura dos Arquivos

```text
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

---

# 🛠 Tecnologias Utilizadas

* Python
* Pandas
* NumPy
* Scikit-Learn
* Joblib
* Streamlit
* Git
* GitHub
* Streamlit Community Cloud
* Jupyter Notebook

---

# ▶️ Instruções para Executar o Notebook

## 1. Clonar o Repositório

```bash
git clone URL_DO_REPOSITORIO
```

## 2. Acessar a Pasta do Projeto

```bash
cd previsao-notas-alunos
```

## 3. Instalar as Dependências

```bash
pip install -r requirements.txt
```

## 4. Executar o Jupyter Notebook

```bash
jupyter notebook
```

Abra o notebook do projeto e execute todas as células.

---

# 🌐 Instruções para Executar o App Streamlit

## 1. Instalar Dependências

```bash
pip install -r requirements.txt
```

## 2. Executar a Aplicação

```bash
streamlit run app.py
```

A aplicação será aberta automaticamente no navegador.

---

# 🔗 Link do App Publicado

Substitua pelo endereço da sua aplicação:

```text
https://seu-app.streamlit.app
```

---

# ⚠️ Limitações

* O modelo foi treinado com um conjunto de dados específico.
* Os resultados dependem da qualidade das informações fornecidas.
* A aplicação não substitui avaliações pedagógicas especializadas.
* O desempenho pode variar para populações diferentes daquelas presentes no dataset utilizado.

---

# ✅ Conclusão

Este projeto demonstrou a aplicação prática de técnicas de Ciência de Dados e Machine Learning na previsão do desempenho acadêmico de estudantes.

Após a comparação entre diferentes algoritmos, o modelo **Gradient Boosting Regressor** apresentou o melhor desempenho, alcançando um coeficiente de determinação de **91,12%**, indicando elevada capacidade de previsão.

Além do treinamento do modelo, foi desenvolvida uma aplicação web utilizando Streamlit, tornando a solução acessível e permitindo que usuários realizem previsões de forma rápida e intuitiva.

O projeto integra conceitos de análise exploratória de dados, pré-processamento, aprendizado supervisionado e desenvolvimento web, evidenciando a utilização de tecnologias modernas para resolução de problemas reais na área educacional.

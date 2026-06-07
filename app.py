import streamlit as st
import pandas as pd
import joblib

# ======================
# CARREGAR MODELO
# ======================

modelo = joblib.load("gradient_boosting_model.joblib")
scaler = joblib.load("minmax_scaler.joblib")
features = joblib.load("model_features.joblib")

st.set_page_config(
    page_title="Previsão de Notas",
    page_icon="📚"
)

st.title("📚 Previsão de Nota Final de Alunos")

st.write("Preencha os dados abaixo:")

# ======================
# CAMPOS
# ======================

school = st.selectbox("Escola", ["Gabriel Pereira (GP)", "Mousinho da Silveira (MS)"])
sex = st.selectbox("Sexo", ["F", "M"])

age = st.slider("Idade", 15, 22, 17)

address = st.selectbox(
    "Localização",
    ["Urbana", "Rural"]
)

famsize = st.selectbox(
    "Tamanho da Família",
    ["Até 3 pessoas", "Mais de 3 pessoas"]
)

Pstatus = st.selectbox(
    "Pais vivem juntos?",
    ["Vivem juntos", "Separados"]
)

Medu = st.selectbox(
    "Escolaridade da Mãe",
    [
        "Sem escolaridade",
        "Ensino Fundamental I",
        "Ensino Fundamental II",
        "Ensino Médio",
        "Ensino Superior"
    ]
)

medu_map = {
    "Sem escolaridade": 0,
    "Ensino Fundamental I": 1,
    "Ensino Fundamental II": 2,
    "Ensino Médio": 3,
    "Ensino Superior": 4
}

Fedu = st.selectbox(
    "Escolaridade do Pai",
    [
        "Sem escolaridade",
        "Ensino Fundamental I",
        "Ensino Fundamental II",
        "Ensino Médio",
        "Ensino Superior"
    ]
)

fedu_map = {
    "Sem escolaridade": 0,
    "Ensino Fundamental I": 1,
    "Ensino Fundamental II": 2,
    "Ensino Médio": 3,
    "Ensino Superior": 4
}

traveltime = st.selectbox(
    "Tempo de deslocamento até a escola",
    [
        "Menos de 15 minutos",
        "15 a 30 minutos",
        "30 minutos a 1 hora",
        "Mais de 1 hora"
    ]
)

traveltime_map = {
    "Menos de 15 minutos": 1,
    "15 a 30 minutos": 2,
    "30 minutos a 1 hora": 3,
    "Mais de 1 hora": 4
}

studytime = st.selectbox(
    "Tempo de estudo semanal",
    [
        "Menos de 2 horas",
        "2 a 5 horas",
        "5 a 10 horas",
        "Mais de 10 horas"
    ]
)

studytime_map = {
    "Menos de 2 horas": 1,
    "2 a 5 horas": 2,
    "5 a 10 horas": 3,
    "Mais de 10 horas": 4
}

failures = st.slider(
    "Reprovações anteriores",
    0, 4, 0
)

absences = st.number_input(
    "Faltas",
    0,
    100,
    0
)

G1 = st.slider(
    "Nota 1º Período",
    0,
    20,
    10
)

G2 = st.slider(
    "Nota 2º Período",
    0,
    20,
    10
)

# ======================
# CHECKBOXES
# ======================

schoolsup = st.checkbox("Suporte escolar")
famsup = st.checkbox("Suporte familiar")
paid = st.checkbox("Aulas particulares")
activities = st.checkbox("Atividades extracurriculares")
nursery = st.checkbox("Frequentou creche")
higher = st.checkbox("Deseja ensino superior")
internet = st.checkbox("Possui internet")
romantic = st.checkbox("Relacionamento amoroso")

famrel = st.slider("Relacionamento familiar", 1, 5, 3)
freetime = st.slider("Tempo livre", 1, 5, 3)
goout = st.slider("Saídas com amigos", 1, 5, 3)
Dalc = st.slider("Álcool dias úteis", 1, 5, 1)
Walc = st.slider("Álcool fim de semana", 1, 5, 1)
health = st.slider("Saúde", 1, 5, 3)

# ======================
# PROFISSÃO DOS PAIS
# ======================

Mjob = st.selectbox(
    "Profissão da Mãe",
    [
    "Dona de casa",
    "Área da saúde",
    "Outras profissões",
    "Prestação de serviços",
    "Professora"
    ]

)

mjob_map = {
    "Dona de casa": "at_home",
    "Área da saúde": "health",
    "Outras profissões": "other",
    "Prestação de serviços": "services",
    "Professora": "teacher"
}

Fjob = st.selectbox(
    "Profissão do Pai",
    [
    "Dono de casa",
    "Área da saúde",
    "Outras profissões",
    "Prestação de serviços",
    "Professor"
    ]
)

fjob_map = {
    "Dono de casa": "at_home",
    "Área da saúde": "health",
    "Outras profissões": "other",
    "Prestação de serviços": "services",
    "Professor": "teacher"
}

reason = st.selectbox(
    "Motivo da escolha da escola",
    [
    "Qualidade do curso",
    "Proximidade de casa",
    "Outro motivo",
    "Reputação da escola"
    ]
)

reason_map = {
    "Qualidade do curso": "course",
    "Proximidade de casa": "home",
    "Outro motivo": "other",
    "Reputação da escola": "reputation"
}


guardian = st.selectbox(
    "Responsável",
    [
    "Pai",
    "Mãe",
    "Outro responsável"
    ]
)

guardian_map = {
    "Pai": "father",
    "Mãe": "mother",
    "Outro responsável": "other"
}

# ======================
# PREDIÇÃO
# ======================

if st.button("Prever Nota"):

    dados = pd.DataFrame(
        0,
        index=[0],
        columns=features
    )

    dados["school"] = 1 if "MS" in school else 0
    dados["sex"] = 1 if sex == "M" else 0
    dados["address"] = 1 if address == "Urbana" else 0
    dados["famsize"] = 1 if famsize == "Mais de 3 pessoas" else 0
    dados["Pstatus"] = 1 if Pstatus == "Vivem juntos" else 0

    dados["age"] = age
    dados["Medu"] = medu_map[Medu]
    dados["Fedu"] = medu_map[Fedu]
    dados["traveltime"] = traveltime_map[traveltime]
    dados["studytime"] = studytime_map[studytime]
    dados["failures"] = failures
    dados["absences"] = absences
    dados["G1"] = G1
    dados["G2"] = G2

    dados["schoolsup"] = int(schoolsup)
    dados["famsup"] = int(famsup)
    dados["paid"] = int(paid)
    dados["activities"] = int(activities)
    dados["nursery"] = int(nursery)
    dados["higher"] = int(higher)
    dados["internet"] = int(internet)
    dados["romantic"] = int(romantic)

    dados["famrel"] = famrel
    dados["freetime"] = freetime
    dados["goout"] = goout
    dados["Dalc"] = Dalc
    dados["Walc"] = Walc
    dados["health"] = health

    dados[f"Mjob_{mjob_map[Mjob]}"] = 1
    dados[f"Fjob_{fjob_map[Fjob]}"] = 1
    dados[f"reason_{reason_map[reason]}"] = 1
    dados[f"guardian_{guardian_map[guardian]}"] = 1

    dados_escalados = scaler.transform(dados)

    previsao = modelo.predict(dados_escalados)

    st.success(
        f"🎯 Nota Final Prevista: {previsao[0]:.2f}"
    )
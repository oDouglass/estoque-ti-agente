import streamlit as st


st.set_page_config(
    page_title="Central de Conhecimento de TI",
    page_icon="💻",
)


st.title("💻 Central de Conhecimento de TI")

st.write(
    "Agente inteligente para consulta à base de conhecimento "
    "do Estoque de TI."
)

pergunta = st.text_input(
    "Digite sua pergunta:"
)

if st.button("Perguntar"):
    if pergunta:
        st.info(f"Pergunta recebida: {pergunta}")
    else:
        st.warning("Digite uma pergunta.")
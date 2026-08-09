import streamlit as st

from app.rag import criar_vectorstore, responder


st.set_page_config(
    page_title="Estoque TI Agente",
    page_icon="💻",
    layout="centered",
)


st.title("💻 Estoque TI Agente")

st.write(
    "Central de conhecimento do Estoque de TI."
)

st.caption(
    "Faça perguntas sobre os procedimentos disponíveis "
    "na base de conhecimento."
)


@st.cache_resource
def carregar_base():

    return criar_vectorstore()


try:
    vectorstore = carregar_base()

except Exception as erro:

    st.error(
        f"Não foi possível carregar a base de conhecimento: {erro}"
    )

    st.stop()


pergunta = st.text_input(
    "Digite sua pergunta:",
    placeholder="Ex.: Qual é o prazo para disponibilizar um notebook?",
)


if st.button("Perguntar", type="primary"):

    if not pergunta.strip():

        st.warning(
            "Digite uma pergunta antes de continuar."
        )

    else:

        with st.spinner("Consultando a base de conhecimento..."):

            resposta, fontes = responder(
                pergunta,
                vectorstore,
            )

            st.subheader("Resposta")

            st.write(resposta)


            if fontes:

                st.subheader("Fontes consultadas")

                for fonte in fontes:

                    st.markdown(
                        f"- `{fonte}`"
                    )
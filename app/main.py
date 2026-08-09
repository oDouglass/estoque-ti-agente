import streamlit as st

from app.rag import criar_vectorstore, responder

# config pagina

st.set_page_config(
    page_title="Estoque TI Agente",
    page_icon="💻",
    layout="centered",
)

# visual

st.markdown(
    """
    <style>

    .main-title {
        text-align: center;
        font-size: 2.4rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }

    .subtitle {
        text-align: center;
        color: #6b7280;
        font-size: 1rem;
        margin-bottom: 2rem;
    }

    .answer-box {
        padding: 1.2rem;
        border-radius: 12px;
        border: 1px solid #d1d5db;
        margin-top: 1rem;
        margin-bottom: 1.5rem;
    }

    .footer {
        text-align: center;
        color: #9ca3af;
        font-size: 0.8rem;
        margin-top: 3rem;
        padding-top: 1rem;
        border-top: 1px solid #e5e7eb;
    }

    </style>
    """,
    unsafe_allow_html=True,
)

# cabecalho

st.markdown(
    '<div class="main-title">💻 Estoque TI Agente</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="subtitle">'
    'Central inteligente de conhecimento do Estoque de TI'
    '</div>',
    unsafe_allow_html=True,
)

# sidebar

with st.sidebar:

    st.header("Sobre o agente")

    st.write(
        "Agente de inteligência artificial desenvolvido "
        "para responder perguntas com base na documentação "
        "do Estoque de TI."
    )

    st.divider()

    st.markdown("### Tecnologias")

    st.write("🧠 Gemini")
    st.write("🔎 FAISS")
    st.write("🔗 LangChain")
    st.write("🌐 Streamlit")

    st.divider()

    st.markdown("### Base de conhecimento")

    st.write("📄 Documentos PDF")
    st.write("📊 Inventário CSV")

    st.caption(
        "Projeto desenvolvido para o Challenge "
        "Alura Agentes."
    )

# carreg base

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

# pergunta

st.subheader("🔎 Faça uma pergunta")

pergunta = st.text_area(
    "Pergunta",
    placeholder=(
        "Ex.: Qual é o prazo para disponibilizar um notebook?"
    ),
    height=100,
    label_visibility="collapsed",
)

# botton

coluna_esquerda, coluna_direita = st.columns(
    [1, 2]
)

with coluna_direita:

    consultar = st.button(
        "🔎 Consultar agente",
        type="primary",
        use_container_width=True,
    )

# process

if consultar:

    if not pergunta.strip():

        st.warning(
            "Digite uma pergunta antes de consultar o agente."
        )

    else:

        with st.spinner(
            "Consultando a base de conhecimento..."
        ):

            resposta, fontes = responder(
                pergunta,
                vectorstore,
            )

        # resposta

        st.subheader("💡 Resposta")

        st.markdown(
            f"""
            <div class="answer-box">
                {resposta}
            </div>
            """,
            unsafe_allow_html=True,
        )

        # fontes

        if fontes:

            with st.expander(
                "📚 Fontes consultadas",
                expanded=True,
            ):

                for fonte in fontes:

                    st.markdown(
                        f"📄 `{fonte}`"
                    )

# rodapé

st.markdown(
    """
    <div class="footer">
        Estoque TI Agente • Base de conhecimento corporativa
    </div>
    """,
    unsafe_allow_html=True,
)
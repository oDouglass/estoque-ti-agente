from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings,
)

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.vectorstores import FAISS

from app.config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
    GEMINI_EMBEDDING_MODEL,
)

from app.documents import carregar_documentos


def criar_vectorstore():

    documentos = carregar_documentos()

    if not documentos:
        raise ValueError(
            "Nenhum documento encontrado em data/documents."
        )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150,
    )

    chunks = splitter.split_documents(documentos)

    embeddings = GoogleGenerativeAIEmbeddings(
        model=GEMINI_EMBEDDING_MODEL,
        google_api_key=GEMINI_API_KEY,
    )

    vectorstore = FAISS.from_documents(
        chunks,
        embeddings,
    )

    return vectorstore


def criar_modelo():

    return ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        google_api_key=GEMINI_API_KEY,
        temperature=0.2,
    )


def responder(pergunta):

    vectorstore = criar_vectorstore()

    documentos_relevantes = vectorstore.similarity_search(
        pergunta,
        k=3,
    )

    contexto = "\n\n".join(
        documento.page_content
        for documento in documentos_relevantes
    )

    prompt = f"""
Você é o agente de conhecimento do Estoque de TI
da empresa fictícia NexaTech Serviços Digitais.

Sua função é responder perguntas utilizando SOMENTE
as informações presentes no contexto fornecido.

Se a resposta não estiver no contexto, diga claramente
que a informação não foi encontrada na base de conhecimento.

Não invente informações.

Contexto:

{contexto}

Pergunta:

{pergunta}

Responda em português do Brasil de forma clara e objetiva.
"""

    modelo = criar_modelo()

    resposta = modelo.invoke(prompt)

    if isinstance(resposta.content, list):
        textos = []

        for item in resposta.content:
            if isinstance(item, dict) and item.get("type") == "text":
                textos.append(item.get("text", ""))

        return "\n".join(textos)

    return resposta.content
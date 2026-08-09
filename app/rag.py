from langchain_community.vectorstores import FAISS
from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings,
)
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.config import (
    GEMINI_API_KEY,
    GEMINI_EMBEDDING_MODEL,
    GEMINI_MODEL,
)
from app.document_loader import carregar_documentos


def criar_embeddings():
    return GoogleGenerativeAIEmbeddings(
        model=GEMINI_EMBEDDING_MODEL,
        google_api_key=GEMINI_API_KEY,
    )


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

    embeddings = criar_embeddings()

    return FAISS.from_documents(
        chunks,
        embeddings,
    )


def criar_modelo():
    return ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        google_api_key=GEMINI_API_KEY,
        temperature=0.2,
    )


def gerar_contexto(documentos):
    return "\n\n".join(
        documento.page_content
        for documento in documentos
    )


def formatar_resposta(resposta):
    if isinstance(resposta.content, list):
        textos = []

        for item in resposta.content:
            if isinstance(item, dict) and item.get("type") == "text":
                textos.append(item.get("text", ""))

        return "\n".join(textos)

    return resposta.content


def responder(pergunta, vectorstore):
    documentos_relevantes = vectorstore.similarity_search(
        pergunta,
        k=3,
    )

    contexto = gerar_contexto(documentos_relevantes)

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

    return formatar_resposta(resposta)
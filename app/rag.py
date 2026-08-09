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
        k=6,
    )

    contexto = gerar_contexto(documentos_relevantes)

    prompt = f"""
Você é o agente de conhecimento do Estoque de TI
da empresa fictícia NexaTech Serviços Digitais.

Sua função é responder perguntas utilizando SOMENTE
as informações presentes no contexto fornecido.

REGRAS IMPORTANTES:

1. Não invente informações.
2. Se a pergunta for sobre disponibilidade, status,
   patrimônio, modelo, localização ou responsável por
   um equipamento, priorize as informações do inventário.
3. Se a pergunta for sobre políticas ou procedimentos,
   utilize os documentos de política e procedimento.
4. Se houver informações relevantes em mais de uma fonte,
   combine as informações de forma clara.
5. Se a informação realmente não estiver no contexto,
   informe que ela não foi encontrada na base de conhecimento.
6. Quando responder sobre equipamentos, mencione o
   patrimônio quando essa informação estiver disponível.


Contexto:

{contexto}

Pergunta:

{pergunta}

Responda em português do Brasil de forma clara e objetiva.
"""

    modelo = criar_modelo()

    resposta = modelo.invoke(prompt)

    texto_resposta = formatar_resposta(resposta)

    fontes = []

    for documento in documentos_relevantes:

        fonte = documento.metadata.get("source")

        if fonte and fonte not in fontes:
            fontes.append(fonte)

    return texto_resposta, fontes
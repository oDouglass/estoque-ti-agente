from pathlib import Path

from langchain_core.documents import Document


DOCUMENTS_PATH = Path("data/documents")


def carregar_documentos():
    documentos = []

    for arquivo in DOCUMENTS_PATH.glob("*.md"):
        texto = arquivo.read_text(encoding="utf-8")

        documentos.append(
            Document(
                page_content=texto,
                metadata={
                    "source": arquivo.name
                }
            )
        )

    return documentos
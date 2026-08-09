from pathlib import Path
import csv

from langchain_core.documents import Document
from pypdf import PdfReader


DOCUMENTS_PATH = Path("data/documents")


def carregar_pdf(caminho):
    documentos = []

    leitor = PdfReader(caminho)

    for numero_pagina, pagina in enumerate(leitor.pages, start=1):

        texto = pagina.extract_text() or ""

        if texto.strip():

            documentos.append(
                Document(
                    page_content=texto,
                    metadata={
                        "source": caminho.name,
                        "type": "pdf",
                        "page": numero_pagina,
                    },
                )
            )

    return documentos


def carregar_csv(caminho):
    documentos = []
    linhas = []

    with open(
        caminho,
        "r",
        encoding="utf-8-sig",
        newline="",
    ) as arquivo:

        leitor = csv.DictReader(arquivo)

        for numero_linha, linha in enumerate(leitor, start=2):

            conteudo = "\n".join(
                f"{chave}: {valor}"
                for chave, valor in linha.items()
            )

            linhas.append(conteudo)

            documentos.append(
                Document(
                    page_content=conteudo,
                    metadata={
                        "source": caminho.name,
                        "type": "csv",
                        "row": numero_linha,
                    },
                )
            )

    # Documento consolidado com todo o inventário
    if linhas:

        inventario_completo = "\n\n".join(linhas)

        documentos.append(
            Document(
                page_content=(
                    "INVENTÁRIO COMPLETO DE EQUIPAMENTOS DE TI\n\n"
                    + inventario_completo
                ),
                metadata={
                    "source": caminho.name,
                    "type": "csv_inventory",
                },
            )
        )

    return documentos


def carregar_markdown(caminho):
    texto = caminho.read_text(
        encoding="utf-8"
    )

    return [
        Document(
            page_content=texto,
            metadata={
                "source": caminho.name,
                "type": "markdown",
            },
        )
    ]


def carregar_documentos():

    documentos = []

    if not DOCUMENTS_PATH.exists():
        raise FileNotFoundError(
            f"A pasta de documentos não foi encontrada: {DOCUMENTS_PATH}"
        )

    for arquivo in DOCUMENTS_PATH.iterdir():

        if arquivo.suffix.lower() == ".pdf":

            documentos.extend(
                carregar_pdf(arquivo)
            )

        elif arquivo.suffix.lower() == ".csv":

            documentos.extend(
                carregar_csv(arquivo)
            )

        elif arquivo.suffix.lower() == ".md":

            documentos.extend(
                carregar_markdown(arquivo)
            )

    return documentos
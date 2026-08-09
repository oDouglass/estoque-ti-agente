from app.document_loader import carregar_documentos


documentos = carregar_documentos()


print(f"\nDocumentos carregados: {len(documentos)}\n")


for documento in documentos:

    print("-" * 60)

    print("Fonte:", documento.metadata.get("source"))

    print("Tipo:", documento.metadata.get("type"))

    print("Metadados:", documento.metadata)

    print("\nConteúdo:")

    print(documento.page_content[:300])
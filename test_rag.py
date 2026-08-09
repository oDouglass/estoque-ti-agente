from app.rag import criar_vectorstore, responder


vectorstore = criar_vectorstore()


pergunta = "Qual é o prazo para disponibilizar um notebook?"


resposta = responder(
    pergunta,
    vectorstore,
)


print("\nPergunta:")
print(pergunta)

print("\nResposta:")
print(resposta)
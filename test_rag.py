from app.rag import criar_vectorstore, responder


vectorstore = criar_vectorstore()


pergunta = "Existe algum notebook disponível no estoque?"


resposta = responder(
    pergunta,
    vectorstore,
)


print("\nPergunta:")
print(pergunta)

print("\nResposta:")
print(resposta)
from app.rag import responder


pergunta = "Quem precisa aprovar uma solicitação de notebook?"


resposta = responder(pergunta)


print("\nPergunta:")
print(pergunta)

print("\nResposta:")
print(resposta)
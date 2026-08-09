from app.rag import criar_vectorstore, responder


vectorstore = criar_vectorstore()


pergunta = "Existe algum notebook disponível no estoque?"


resposta, fontes = responder(
    pergunta,
    vectorstore,
)


print("\nPergunta:")
print(pergunta)

print("\nResposta:")
print(resposta)

print("\nFontes consultadas:")

for fonte in fontes:
    print(f"- {fonte}")
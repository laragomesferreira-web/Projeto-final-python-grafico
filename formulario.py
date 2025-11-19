def formulario():
    print("===== FORMULÁRIO DE PESQUISA =====")

    nome = input("1) Qual é o seu nome? ")
    idade = input("2) Qual é a sua idade? ")
    frutas = input("3) Quantas vezes por semana você consome frutas? ")
    saude = input(
        "4) O que voce acha da sua alimentação?\n"
        "(1) Muito saudável\n"
        "(2) Saudável\n"
        "(3) Regular\n"
        "(4) Pouco saudável\n"
        "(5) Nada saudável\n"
        "Escolha o número: "
    )

    print("\n===== RESPOSTAS REGISTRADAS =====")
    print(f"Nome: {nome}")
    print(f"Idade: {idade}")
    print(f"Consumo de frutas por semana: {frutas}")
    print(f"Classificação da alimentação: {saude}")

    print("\nObrigado por responder!")

formulario()
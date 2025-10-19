def verificar_senha(senha):
    #critério A: pelo menos 8 caracteres
    comprimento_valido = len(senha) >= 8

    #Critério B: pelo menos um número
    contem_numero = any(char.isdigit() for char in senha)

    if comprimento_valido and contem_numero:
        print("Senha válida")
    else:
        print("Senha inválida. Motivos: ")
        if not comprimento_valido:
            print("- Deve conter pelo menos 8 caractere. ")
        if not contem_numero:
            print("- Deve conter pelo menos um número. ")

#Solicita a senha do usuário
senha_usuario = input("Digite sua senha: ")
verificar_senha(senha_usuario)
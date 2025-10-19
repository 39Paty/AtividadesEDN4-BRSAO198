def calculadora():
    print("Operações disponivel: ")
    print("1 - Adição (=)")
    print("2 - Subtração (-)")
    print("3 - Multiplicação (*)")
    print("4 - Divisão (/)")

    escolha = input("Escolha a opração(1/2/3/4): ")

    try:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        if escolha == '1':
            resultado = num1 + num2
            operador = '+'
        elif escolha == '2':
            resultado = num1 - num2
            operador = '-'
        elif escolha == '3':
            resultado = num1 * num2
            operador = '*'
        elif escolha == '4':
            if num2 == 0:
                print("Erro: divisão por zero não é permitida.")
                return
            resultado = num1 / num2
            operador = '/'
        else:
            print("Opção inválida.")
            return
        
        print(f"{num1} {operador} {num2} = {resultado}")
    
    except ValueError:
        print("Entrada inválida. Certifique-se de digitar números.")

# Executar a calculadora
calculadora()
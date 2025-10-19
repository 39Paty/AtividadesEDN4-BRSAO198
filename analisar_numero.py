def analisar_numero():
    pares = 0
    impares = 0

    print("Digite numeros para analisar(digite'sair' para encerrar): ")
    while True:
        entrada = input("Número: ")
        if entrada.lower() == 'sair':
            break
        try:
            numero = int(entrada)
            if numero % 2 == 0:
                print(f"{numero} é par.")
                pares += 1
            else: 
                print(f"{numero} é ímpar.")
                impares += 1
        except ValueError:
            print("Entrada inválida. Digite um número inteiro ou 'sair'. ")
    
    print("\nResumo da análise: ")
    print(f"Total de números pares: {pares}")
    print(f"Total de números ímpares: {impares}")

# Executar o programa
analisar_numero()
def registrar_notas():
    notas = []
    while True:
        nome = input("Digite o nome do aluno(ou 'sair' para encerrar): ")
        if nome.lower() == 'sair':
            break
        try:
            nota = float(input(f"Digite a nota de {nome}: "))
            notas.append(nota)
        except ValueError:
            print("Nota inválida. Digite um número. ")
    
    if notas:
        media = sum(notas) / len(notas)
        print(f"\nTotal de alunos: {len(notas)}")
        print(f"Média da turma: {media:.2f}")
    else:
        print("Nenhuma nota registrada.")

#Executar o programa
registrar_notas()
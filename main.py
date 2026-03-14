import cadastro

print("-" * 10)

#entrada de dados

nome_input = input("Digite o nome do aluno: ")
nota_input = float(input("Digite a nota do aluno: "))

novo_aluno = cadastro.inserir_registros(nome_input, nota_input)

print("\nGerando a ficha do Aluno...\n")

cadastro.exibir_detalhes(novo_aluno)
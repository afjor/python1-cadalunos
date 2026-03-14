import cadastro

print ("-" * 20)
print (" Cadastro de Alunos ")
print ("-" * 20)

# Entrada de dados
nome_input = input("Digite o nome do aluno: ")
nota_input = float(input("Digte a nota do aluno: "))

# Processamento
novo_aluno = cadastro.inserir(nome_input, nota_input)

print("\nGerando a ficha do Aluno")
cadastro.exibir_detalhes(novo_aluno)
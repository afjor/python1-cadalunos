# inserir um registro
# alterar um registro
# deletar um registro
# consultar um registo

def inserir(nome,nota):
    aluno = {
        "nome" : nome,
        "nota" : nota,
        "status" : "Aprovado" if nota >=6 else "Reprovado"
    }
    return  aluno

def exibir_detalhes (aluno):
    print("-" * 10)
    print(f"Aluno: {aluno['nome']} \n")
    print(f"Nota: {aluno['nota']} \n")
    print(f"Situação: {aluno['status']}")
    print("-" * 10)
    
    
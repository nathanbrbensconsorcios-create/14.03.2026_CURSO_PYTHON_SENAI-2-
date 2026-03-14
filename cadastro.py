# inserir um registro
# alterar um registro
# deletar um registro
# consultar um registro

def inserir_registros(nome, nota):

    aluno = {
        "Nome": nome, 
        "Nota": nota,
        "Status": "Aprovado" if nota >= 6 else "Reprovado"
    }
    return aluno

def exibir_detalhes(aluno):
    print("-" * 10)
    print(f"Nome: {aluno['Nome']}")
    print(f"Nota: {aluno['Nota']}")
    print(f"Status: {aluno['Status']}")
    print("-" * 10)

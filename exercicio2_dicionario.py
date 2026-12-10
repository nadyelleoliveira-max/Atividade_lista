# produto={
#     'id: 101'
#     'nome':'notebook'
#     'gamer',
#     'preco': 5500.00,
#     'estoque': 5
# }


#ATIVIDADE DE DICIONARIO
#humilhação1
nom=input("qual teu nome?:")
cpf=int(input("cpf?:"))
age=int(input("qual tua idade fia?:"))


agenda={
    "chave(cpf)":cpf,
    "idade":age,
    "nome":nom,
}

lista.appen(agenda)
if age:67





dados = {}
backup = {}
while True:
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    dados[nome] = idade
    backup[nome] = idade
    if len(dados) == 5:
        print(dados)
        dados.clear()
        print("Dados apagados!")
        print("Backup:", backup)
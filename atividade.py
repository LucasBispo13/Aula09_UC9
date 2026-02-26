'''
Cenário
 
A empresa Devoc Technology está desenvolvendo um sistema simples de calculadora para uso interno dos funcionários do setor financeiro.
 
O sistema precisa realizar as principais operações matemáticas básicas:
Soma
Subtração
Multiplicação
Divisão
Você foi contratado(a) como desenvolvedor(a) júnior para criar as funções responsáveis por essas operações.
 
🔧 O que você deve fazer
 
Criar as seguintes funções:
somar(n1, n2)
subtrair(n1, n2)
multiplicar(n1, n2)
dividir(n1, n2)
Cada função deve:
Receber dois números como parâmetro
Retornar o resultado da operação
Criar duas variáveis com valores numéricos
Chamar cada função
Exibir os resultados no console
 
💻 Exemplo de saída esperada
Soma: 25
Subtração: 5
Multiplicação: 150
Divisão: 2
 
💡 DICA IMPORTANTE 
 
Use return dentro das funções e utilize print() fora delas para mostrar os resultados.
 
✅ Critérios para a atividade estar correta
Criar todas as funções solicitadas
Utilizar parâmetros corretamente
Utilizar return
Chamar as funções corretamente
Exibir os resultados no console
 
⭐ Desafio Extra (Opcional – Bônus)
 
Criar uma função chamada:
porcentagem(valor, percentual)
Ela deve:
Receber um valor e um percentual
Retornar quanto é aquele percentual do valor informado
💻 Exemplo:
porcentagem(200, 10)
Saída esperada:
10% de 200 é 20

'''

n1 = float(input("coloque o primeiro numero "))
n2 = float(input("coloque o segundo numero "))
n3 = float(input("coloque o valor da porcentagem "))


def somar(n1, n2):
    return n1 + n2

def dividir(n1, n2):
    return n1 / n2

def multiplicar(n1, n2):
    return n1 * n2

def subitrair(n1, n2):
    return n1 - n2

def porcentagem(n1, n3):
    return n3 * n1 / 100




print("o resutado da soma é",somar(n1,n2))
print("o resutado da subitração é", subitrair(n1,n2))
print("o resutado da divisão é", dividir(n1,n2))
print("o resutado da multiplicação é", multiplicar(n1,n2))
print(n3,"% de", n1, "é", porcentagem(n1,n3))
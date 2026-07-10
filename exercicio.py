'''
while True:
    nome = str(input("Digite o seu nome: "))
    idade = (input("Digite sua idade: "))

    if nome and idade:
        #idade_int = int(idade)

        print(f"idade: {idade}")
        print(f"seu nome é {nome}")
        print(f"seu nome invertido é {nome[::-1]}")

        if " " in nome:
            print("contém espaços em seu nome")
        elif " " not in nome:
            print("não há espaços")

        print(f"seu nome possui {len(nome)}")
        print(f"A primeira letra é {nome[0]}")
        print(f"a ultima letra é {nome[-1]}")

    else:
        print("algum campo está vazio")


nome = input('Digite o seu nome: ') 
idade = input('Digite sua idade: ') 
nome_2 = nome.replace(' ','')
print(nome, idade, nome_2)
print(len(nome), len(nome_2))


#----- utilizar o try e except para tentar transformar o dado de str para int 
while True:
    nome = str(input("Digite o seu nome: "))
    idade = input("Digite sua idade: ")

    if nome and idade:
        try:
            idade_int = int(idade)

            print(f"idade: {idade}")
            print(f"seu nome é {nome}")
            print(f"seu nome invertido é {nome[::-1]}")
        except:
            print("a sua idade tem que ser um número")
        

        if " " in nome:
            print("contém espaços em seu nome")
        elif " " not in nome:
            print("não há espaços")

        nome2 = nome.replace(" ", "")
        print(f"seu nome possui {len(nome2)}")
        print(f"A primeira letra é {nome[0]}")
        print(f"a ultima letra é {nome[-1]}")

    else:
        print("algum campo está vazio")'''


















'''
while True:
    num = input("Digite seu numero para verificar: ")

    def verificar(numero_def):
        if num_int % 2 == 0:
            print("o numero é par")
        else:
            print("o numero é impar")    

    try:
        num_int = int(num)
        verificar(num_int)
    except:
        print("o número precisa ser inteiro")'''










#tentar remover a aparicao de numeros contando como caracteres e negativos

'''
while True:
    nome = input("digite seu nome: ")
    quantidade_de_caracteres = len(nome)

    pequeno = quantidade_de_caracteres < 4
    medio = quantidade_de_caracteres >= 4 and quantidade_de_caracteres <= 6
    grande = quantidade_de_caracteres >= 7

    if pequeno:
        print("nome pequeno")
    elif medio:
        print("medio")
    elif grande:
        print("grande")
    else:
        print("invalido")

'''
    








'''
while True:
    nome = input("Nome: ")
    nome_sem_espaco = nome.replace(" ", "")
    tamanho_nome = len(nome_sem_espaco)
    indice_nome = 0
    nome_novo = ""

    while indice_nome < tamanho_nome:
        letra = nome_sem_espaco[indice_nome]
        nome_novo += "*" + letra
        indice_nome += 1

    print(f"{nome_novo=}")'''









'''
print("Descubra a palavra secreta!")
palavra = input("palavra: ")
usuario = ...
palavra_tentativa = ""
tentativas = 0
letras_acertadas = ""


while palavra != palavra_tentativa:
    
    usuario = str(input("Letra: "))

    if usuario in palavra:
        letras_acertadas += usuario

    palavra_tentativa = ""

    for letra in palavra:
        
        if letra in letras_acertadas:
            palavra_tentativa += letra

        else:
            palavra_tentativa += "*"
            
    print(palavra_tentativa)
    tentativas += 1

print(f"Você encontrou a palavra secreta {palavra}! Isso te levou {tentativas} tentativas")'''




'''
while True:
    nums = [1, 2, 3, 5, 7, 11, 13]
    target = int(input("What is your target? "))

    for i in nums: 
        if i < target:
            try:   
                if nums[i] + nums[i - 1] == target:
                    print(f"That's a solution: {nums[i]} + {nums[i - 1]}")
            except:
                continue

nums = [1, 2, 3, 5, 7, 11, 13]
target = int(input("What is your target? "))

for i in nums:
    x = i + nums.pop(i)
    print(i, x)
    '''
'''
lista = []
while True:
    escolha = input('O que você quer fazer: [S]air, [L]istar, [A]dicionar, [E]xcluir: ').lower()

    if escolha == 's':
        break

    elif escolha == 'l':
        for indice, compra in enumerate(lista):
            print(indice, compra)
    
    elif escolha == 'a':
        adicionar = input('O que você quer adicionar? ')
        lista.append(adicionar)
    
    elif escolha == 'e':
        indice_str = input('Escolha o índice para apagar: ')

        try:
            indice = int(indice_str)
            del lista[indice]
        except ValueError:
            print('Por favor digite número int.')
        except IndexError:
            print('Índice não existe na lista')
        except Exception:
            print('Erro desconhecido')'''
'''
def multiplicar(multiplicador):
    def numerador(numero):
        return numero * multiplicador
    return numerador


x = multiplicar(2)
print(x(4))'''


perguntas = [
    {
        'Pergunta': 'Quanto é 2+2?',
        'Opções': ['1', '3', '4', '5'],
        'Resposta': '4',
    },
    {
        'Pergunta': 'Quanto é 5*5?',
        'Opções': ['25', '55', '10', '51'],
        'Resposta': '25',
    },
    {
        'Pergunta': 'Quanto é 10/2?',
        'Opções': ['4', '5', '2', '1'],
        'Resposta': '5',
    },
]

for exercicio in perguntas:
    print(exercicio['Pergunta'], end='\n\n')
    indice_correto = ''

    for indice, opcao in enumerate(exercicio['Opções']):
        if opcao == exercicio['Resposta']:
            indice_correto = indice

        print(f'{indice}: {opcao}')

    escolha = input('Qual o indice da resposta? ')
    try:
        escolha_int = int(escolha)
    except ValueError:
        print('o valor digitado deve ser um número')
        break
        
    if escolha_int == indice_correto:
        print('parabens, acertou')
    else:
        print('errou')
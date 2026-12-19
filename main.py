import json
 
def carregar_senhas(): 
    try: 
        with open("senhas_comuns.json", "r", encoding="utf-8") as arquivo:
            senhas = json.load(arquivo)
           
            if type(senhas) == list:
                if all(isinstance(senha, str) for senha in senhas):
                    return senhas
                else:
                    print("Erro: Existem elementos que não são textos")
                    return[]
                
            else:
                print("Erro: Lista não carregada")
                return[]
    
    except FileNotFoundError:
        print("O arquivo não existe ou não foi encontrado")
        return[]
    
    except json.JSONDecodeError:
        print("O arquivo JSON está com formato inválido.")
        return[]


senhas = carregar_senhas() 

if not senhas :
    print("Aviso: Não foi possível carregar a lista de senhas comuns. A verificação de senhas comuns estará desativada.")

def analisar_comprimento(senha):
    tamanho = len(senha)
    return tamanho

def analisar_repeticao(senha):
    repeticao = len(set(senha))

    if repeticao < len(senha):
       print("A senha possui caracteres repetidos")
    return repeticao

def analisar_senha_comum(senha, senhas):

    if senha.lower() in senhas:
        return True
    else:
        return False

def analisar_caracteres(senha):
    numeros = []
    maiuscula = []
    minuscula = []
    especiais = []

    caracteres_especiais = "!@#$%&*()-_=+[]{};:,.?/\\"

    for caractere in senha:
         
         numeros.append(caractere.isdigit())
         maiuscula.append(caractere.isupper())
         minuscula.append(caractere.islower())
         especiais.append(caractere in caracteres_especiais)

    tem_numero = any(numeros)
    tem_maiuscula = any(maiuscula)
    tem_minuscula = any(minuscula)
    tem_especial = any(especiais)

    return tem_numero, tem_maiuscula, tem_minuscula, tem_especial 

def analisar_pontuacao(tamanho, tem_numero, tem_maiuscula, tem_minuscula, tem_especial, repeticao, senha_comum):
    
    pontuacao = 0

    if tamanho >= 8:
        pontuacao += 1
    if tamanho >= 12:
        pontuacao += 1
    if tem_numero:
        pontuacao += 1
    if tem_maiuscula:
        pontuacao += 1
    if tem_minuscula:
        pontuacao += 1 
    if tem_especial:
        pontuacao += 1 
    if repeticao < tamanho / 2:
        pontuacao -= 1 
    if senha_comum:
        pontuacao -=1

    if pontuacao < 3:
        classificacao = "Segurança fraca"
    elif pontuacao < 5:
        classificacao = "Segurança média"
    else:
        classificacao = "Segurança forte"    
        
    return pontuacao, classificacao               


print("=== PASSWORD INTELLIGENCE ===")
while True:

    senha = input("Insira sua senha: ")
    if not senha:
        print("Erro: Você precisa digitar uma senha.")

    else:     
        tamanho = analisar_comprimento(senha)
        print(f"Tamanho da senha: {tamanho} caracteres")

        repeticao = analisar_repeticao(senha)
        print(f"Caracteres únicos: {repeticao}")

        senha_comum = analisar_senha_comum(senha, senhas)
        if senha_comum:
            print("Alerta: essa senha é muito comum!")

        tem_numero, tem_maiuscula, tem_minuscula, tem_especial = analisar_caracteres(senha)
        pontuacao, classificacao = analisar_pontuacao(tamanho, tem_numero, tem_maiuscula, tem_minuscula, tem_especial, repeticao, senha_comum)

        print(classificacao)
        print(f"Pontuação: {pontuacao}")
        break
       
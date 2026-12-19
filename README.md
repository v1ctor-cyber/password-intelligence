Password Intelligence 🔐

Projeto desenvolvido em Python com o objetivo de analisar características de senhas, identificar senhas comuns e praticar conceitos de programação aplicados à segurança da informação (AppSec).

Este projeto faz parte da minha trilha de aprendizado em Python e desenvolvimento de ferramentas voltadas à segurança de aplicações.

🎯 Objetivos do projeto

Praticar lógica de programação com Python.

Trabalhar com funções e organização de código.

Aprender validação de dados e tratamento de erros.

Manipular arquivos JSON.

Desenvolver uma ferramenta simples de análise de senhas.

Construir um portfólio inicial na área de AppSec.

⚙️ Funcionalidades implementadas

Análise do comprimento da senha.

Identificação da quantidade de caracteres únicos.

Identificação de caracteres repetidos.

Verificação de senhas presentes em uma lista de senhas comuns.

Identificação de números.

Identificação de letras maiúsculas e minúsculas.

Identificação de caracteres especiais.

Sistema didático de pontuação.

Classificação em segurança fraca, média ou forte.

Carregamento de senhas comuns por arquivo JSON.

Tratamento de erros durante a leitura do arquivo.

Validação do conteúdo carregado.

🧠 Conceitos Python praticados

1. Variáveis e tipos de dados

str: textos.

int: números inteiros.

bool: valores verdadeiro ou falso.

list: listas.

2. Condicionais

if

elif

else

Condicionais aninhadas.

Operadores lógicos: and, or, not.

3. Estruturas de repetição

for

while

break

Percorrer caracteres de uma string.

4. Funções

Criação de funções com def.

Parâmetros e argumentos.

Retorno de valores com return.

Reutilização de funções.

Retorno de múltiplos valores.

5. Listas e conjuntos

Criação e manipulação de listas.

append()

len()

set()

in

all()

any()

6. Métodos de strings

lower()

strip()

isdigit()

isupper()

islower()

7. Tratamento de erros

try

except

FileNotFoundError

JSONDecodeError

8. Manipulação de JSON

Importação do módulo json.

Leitura de arquivos com open().

Carregamento de dados com json.load().

Validação de tipos com type() e isinstance().

📁 Estrutura do projeto

password-intelligence/
│
├── main.py
├── senhas_comuns.json
└── README.md

Descrição dos arquivos

main.py: contém as funções de análise e execução principal do programa.

senhas_comuns.json: contém a lista de senhas comuns utilizada na comparação.

README.md: documentação do projeto e registro dos conhecimentos aplicados.

🚀 Como executar

Instale o Python.

Clone ou baixe este repositório.

Abra a pasta do projeto no VS Code.

Execute o arquivo:

python main.py

Digite uma senha para iniciar a análise.

📊 Sistema de pontuação

O projeto utiliza uma pontuação didática baseada em características da senha:

Comprimento mínimo de 8 caracteres: +1.

Comprimento mínimo de 12 caracteres: +1 adicional.

Presença de números: +1.

Presença de letras maiúsculas: +1.

Presença de letras minúsculas: +1.

Presença de caracteres especiais: +1.

Repetição excessiva de caracteres: -1.

Senha encontrada na lista de senhas comuns: -1.

Classificação utilizada:

Menos de 3 pontos: Segurança fraca.

Menos de 5 pontos: Segurança média.

5 pontos ou mais: Segurança forte.

Importante: essa pontuação é apenas uma heurística educacional. Não representa uma avaliação profissional da força criptográfica de uma senha.

🔒 Observações de segurança

Não utilizar senhas pessoais ou reais durante os testes.

Não armazenar ou compartilhar senhas digitadas.

A lista de senhas comuns é utilizada apenas para fins de comparação.

O sistema de pontuação possui limitações e pode classificar incorretamente algumas senhas.

🛠️ Tecnologias utilizadas

Python 3

JSON

Visual Studio Code

Git e GitHub

📌 Status do projeto

Versão 1.0 — Desenvolvimento inicial concluído.

Projeto funcional com análise básica de senhas, validação de dados e tratamento de erros.
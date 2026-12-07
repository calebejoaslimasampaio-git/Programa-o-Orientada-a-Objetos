from pergunta_multipla_escolha import PerguntaMultiplaEscolha
from pergunta_verdadeiro_falso import PerguntaVerdadeiroFalso


def criar_perguntas():
    """Cria e retorna uma lista contendo todas as perguntas cadastradas para o quiz."""

    perguntas = [

# Pergunta 1: Múltipla Escolha
        PerguntaMultiplaEscolha(
            "Qual linguagem de marcação é fundamental para estruturar páginas web??",
            ["Python", "HTML", "CSS", "SQL"],
            "HTML"
        ),
# Pergunta 2: Verdadeiro ou Falso
        PerguntaVerdadeiroFalso(
            "O Python utiliza a palavra print() para exibir informações na tela ?",
            "Verdadeiro"
        ),
# Pergunta 3: Múltipla Escolha
        PerguntaMultiplaEscolha(
            "Qual dos seguintes softwares é um sistema de controle de versão muito utilizado por desenvolvedores?",
            ["Chrome", "Notepad", "Git", "ChatGPT"],
            "Git"
        ),
# Pergunta 4: Verdadeiro ou Falso (Corrigido para aceitar 'Falso')
        PerguntaVerdadeiroFalso(
            "O HTML é uma linguagem de programação?",
            "Falso"
        ),
# Pergunta 5: Múltipla Escolha
        PerguntaMultiplaEscolha(
                    "Para que serve a linguagem CSS no desenvolvimento web?",
                    [
                        "Gerenciar tabelas e consultas em bancos de dados",
                      "Armazenar dados permanentemente em servidores", 
                      "Criar a lógica de funcionamento e regras de negócio ", 
                      "Estilizar a aparência e o layout das páginas web"
                      ],
                    "Estilizar a aparência e o layout das páginas web"
        ),
# Pergunta 6: Verdadeiro ou Falso (Corrigido para aceitar 'Falso')
        PerguntaVerdadeiroFalso(
                    "O monitor é um dispositivo de entrada?",
                    "Falso"
                ),
        

    ]

    return perguntas
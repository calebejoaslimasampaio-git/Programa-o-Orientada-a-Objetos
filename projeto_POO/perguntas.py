from pergunta_multipla_escolha import PerguntaMultiplaEscolha
from pergunta_verdadeiro_falso import PerguntaVerdadeiroFalso


def criar_perguntas():

    perguntas = [

        PerguntaMultiplaEscolha(
            "Qual linguagem de marcação é fundamental para estruturar páginas web??",
            ["Python", "HTML", "CSS", "SQL"],
            "HTML"
        ),

        PerguntaVerdadeiroFalso(
            "O Python utiliza a palavra print() para exibir informações na tela ?",
            "Verdadeiro"
        ),

        PerguntaMultiplaEscolha(
            "Qual dos seguintes softwares é um sistema de controle de versão muito utilizado por desenvolvedores?",
            ["Chrome", "Notepad", "Git", "ChatGPT"],
            "Git"
        ),

        PerguntaVerdadeiroFalso(
            "O HTML é uma linguagem de programação?",
            "Falso.HTML é uma linguagem de marcação."
        ),

        PerguntaMultiplaEscolha(
                    "Para que serve a linguagem CSS no desenvolvimento web?",
                    ["Gerenciar tabelas e consultas em bancos de dados", "Armazenar dados permanentemente em servidores", "Criar a lógica de funcionamento e regras de negócio ", "Estilizar a aparência e o layout das páginas web"],
                    "Estilizar a aparência e o layout das páginas web"
        ),

        PerguntaVerdadeiroFalso(
                    "O monitor é um dispositivo de entrada?",
                    "Falso. O monitor é um dispositivo de saída."
                ),
        

    ]

    return perguntas
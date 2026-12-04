import tkinter as tk

from jogador import Jogador
from quiz import Quiz
from perguntas import criar_perguntas
from pergunta_multipla_escolha import PerguntaMultiplaEscolha


class InterfaceQuiz:

    def __init__(self, janela):
        self.janela = janela

        self.janela.title("Quiz DS")
        self.janela.geometry("600x450")
        self.janela.config(bg="#2b2b2b")

        self.quiz = None
        self.botoes_resposta = []

        self.mostrar_tela_inicial()

    def limpar_tela(self):
        for elemento in self.janela.winfo_children():
            elemento.destroy()

    def mostrar_tela_inicial(self):
        self.limpar_tela()

        titulo = tk.Label(
            self.janela,
            text="Quiz DS",
            font=("Arial", 24, "bold"),
            bg="#2b2b2b",
            fg="white"
        )
        titulo.pack(pady=30)

        texto = tk.Label(
            self.janela,
            text="Digite seu nome para começar:",
            bg="#2b2b2b",
            fg="white"
        )
        texto.pack()

        self.campo_nome = tk.Entry(self.janela, bg="#3c3f41", fg="white", insertbackground="white")
        self.campo_nome.pack(pady=10)
        

        botao = tk.Button(
            self.janela,
            text="Começar",
            command=self.iniciar_quiz,
            bg="#555555",      
            activeforeground="white",
            relief="raised"
            
            
        )
        botao.pack(pady=20)

    def iniciar_quiz(self):
        nome = self.campo_nome.get().strip()

        if nome == "":
            nome = "Jogador"

        jogador = Jogador(nome)

        self.quiz = Quiz(criar_perguntas(), jogador)

        self.mostrar_pergunta()

    def mostrar_pergunta(self):
        self.limpar_tela()
        self.botoes_resposta = []

        pergunta = self.quiz.obter_pergunta_atual()

        numero = self.quiz.indice_atual + 1
        total = self.quiz.quantidade_perguntas()

        progresso = tk.Label(
            self.janela,
            text=f"Pergunta {numero} de {total}",
            bg="#2b2b2b",
            fg="white"
        )
        progresso.pack(pady=15)

        enunciado = tk.Label(
            self.janela,
            text=pergunta.enunciado,
            font=("Arial", 16, "bold"),
            wraplength=500,
            bg="#2b2b2b",
            fg="white"
        )
        enunciado.pack(pady=20)

        if isinstance(pergunta, PerguntaMultiplaEscolha):
            alternativas = pergunta.alternativas
        else:
            alternativas = ["Verdadeiro", "Falso"]

        for alternativa in alternativas:

            botao = tk.Button(
                self.janela,
                text=alternativa,
                width= 45,
                height= 2,
                wraplength= 400,
                justify="center",
                bg="#3c3f41",
                fg="white",
                activebackground="#4e5254",
                activeforeground="white",
                command=lambda resposta=alternativa: self.responder(resposta)
            )

            botao.pack(pady=5)
            self.botoes_resposta.append(botao)

    def responder(self, resposta):
        resultado = self.quiz.responder(resposta)

        for botao in self.botoes_resposta:
            botao.config(state="disabled")

        if resultado:
            mensagem = "Resposta correta! Você ganhou pontos."
        else:
            mensagem = "Resposta incorreta! Você perdeu pontos."

        texto = tk.Label(
            self.janela,
            text=mensagem,
            font=("Arial", 12, "bold"),
            bg="#2b2b2b",
            fg="write"
            
        )
        texto.pack(pady=15)

        proximo = tk.Button(
            self.janela,
            text="Próxima pergunta",
            command=self.avancar,
            bg="#3c3f41",
            fg="write",
            activebackground="#4e5254",
            activeforeground="write"
        )
        proximo.pack(pady=10)

    def avancar(self):
        if self.quiz.proxima_pergunta():
            self.mostrar_pergunta()
        else:
            self.mostrar_resultado()

    def mostrar_resultado(self):
        self.limpar_tela()

        jogador = self.quiz.jogador

        titulo = tk.Label(
            self.janela,
            text="FIM DO QUIZ!",
            font=("Arial", 24, "bold"),
            bg="#2b2b2b",
            fg="write"
        )
        titulo.pack(pady=30)

        nome = tk.Label(
            self.janela,
            text=f"Jogador: {jogador.nome}",
            bg="#2b2b2b",
            fg="write"
        )
        nome.pack(pady=5)

        pontos = tk.Label(
            self.janela,
            text=f"Pontuação: {jogador.consultar_pontuacao()}",
            bg="#2b2b2b",
            fg="write"
        )
        pontos.pack(pady=5)

        acertos = tk.Label(
            self.janela,
            text=f"Acertos: {jogador.acertos}",
            bg="#2b2b2b",
            fg="write"
        )
        acertos.pack(pady=5)

        botao = tk.Button(
            self.janela,
            text="Jogar novamente",
            command=self.mostrar_tela_inicial,
            bg="#3c3f41",
            fg="write",
            activebackground= "#4e5254",
            activeforeground="white"
        )
        botao.pack(pady=20)
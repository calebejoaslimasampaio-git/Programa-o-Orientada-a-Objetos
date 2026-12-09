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

        # Define a cor de fundo padrão da janela principal para cinza escuro
        self.janela.config(bg="#2b2b2b")

        self.quiz = None
        self.botoes_resposta = []

        # Exibe a tela de login/boas-vindas ao iniciar o programa
        self.mostrar_tela_inicial()

    def limpar_tela(self):
        """Remove todos os elementos (widgets) atuais da janela para atualizar a tela."""
        for elemento in self.janela.winfo_children():
            elemento.destroy()

    def mostrar_tela_inicial(self):
        """Cria os componentes da tela inicial para o usuário digitar o nome."""
        self.limpar_tela()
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
            fg="white",
            activebackground="#777777",      
            activeforeground="white",
            relief="raised",
            bd=2,
            font=("Arial", 11, "bold")
            
            
        )
        botao.pack(pady=20)

    def iniciar_quiz(self):
        """Inicializa o jogador, carrega as perguntas e inicia o quiz de fato."""
        nome = self.campo_nome.get().strip()

        if nome == "":
            nome = "Jogador"

        jogador = Jogador(nome)

        self.quiz = Quiz(criar_perguntas(), jogador)

        self.mostrar_pergunta()

    def mostrar_pergunta(self):
        """Exibe na tela a pergunta atual do quiz e suas respectivas alternativas."""
        self.limpar_tela()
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

# Verifica se é múltipla escolha ou verdadeiro/falso para definir as opções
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
        """Processa a resposta escolhida, valida o acerto e desativa os botões."""
        resultado = self.quiz.responder(resposta)

        for botao in self.botoes_resposta:
            botao.config(state="disabled")

        if resultado:
            mensagem = "Resposta correta! Você ganhou pontos."
            cor_msg = "#5ec26a"  # Verde para acerto
        else:
            mensagem = "Resposta incorreta! Você perdeu pontos."
            cor_msg = "#e05555"  # Vermelho para erro

        texto = tk.Label(
            self.janela,
            text=mensagem,
            font=("Arial", 12, "bold"),
            bg="#2b2b2b",
            fg=cor_msg
            
        )
        texto.pack(pady=15)

        proximo = tk.Button(
            self.janela,
            text="Próxima pergunta",
            command=self.avancar,
            bg="#3c3f41",
            fg="white",
            activebackground="#4e5254",
            activeforeground="white"
        )
        proximo.pack(pady=10)

    def avancar(self):
        """Avança para a próxima pergunta ou exibe o resultado final se o quiz acabou."""
        if self.quiz.proxima_pergunta():
            self.mostrar_pergunta()
        else:
            self.mostrar_resultado()

    def mostrar_resultado(self):
        """Exibe a tela final com o resumo da pontuação e desempenho do jogador."""
        self.limpar_tela()

        jogador = self.quiz.jogador

        titulo = tk.Label(
            self.janela,
            text="FIM DO QUIZ!",
            font=("Arial", 24, "bold"),
            bg="#2b2b2b",
            fg="white"
        )
        titulo.pack(pady=30)

# Caixa decorativa centralizada para organizar as estatísticas do jogador
        caixa_info = tk.LabelFrame(
            self.janela,
            text=" Resumo do Desempenho ",
            font=("Arial", 11, "bold"),
            bg="#2b2b2b",
            fg="white",
            bd=2,
            relief="groove"
        )
        caixa_info.pack(pady=10, ipadx=30, ipady=10)

        lbl_nome = tk.Label(
            caixa_info,
            text=f"Jogador: {jogador.nome}",
            font=("Arial", 12),
            bg="#2b2b2b",
            fg="white",
            anchor="center"
        )
        lbl_nome.pack( pady=5, padx=10, fill="x")

        lbl_pontos = tk.Label(
            caixa_info,
            text=f"Pontuação: {jogador.consultar_pontuacao()}",
            font=("Arial", 12),
            bg="#2b2b2b",
            fg="white"
        )
        lbl_pontos.pack(pady=5, padx=10, fill="x")

        lbl_acertos = tk.Label(
            caixa_info,
            text=f"Acertos: {jogador.acertos} / {self.quiz.quantidade_perguntas()}",
            font=("Arial", 12),
            bg="#2b2b2b",
            fg="white"
        )
        lbl_acertos.pack(pady=5, padx=10, fill="x")

        botao = tk.Button(
            self.janela,
            text="Jogar novamente",
            command=self.mostrar_tela_inicial,
            bg="#555555",
            fg="white",
            activebackground= "#777777",
            activeforeground="white",
            relief="raised",
            bd=2,
            font=("Arial", 11, "bold")
        )
        botao.pack(pady=20)
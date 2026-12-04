class Jogador:

    def __init__(self, nome):
        self.nome = nome
        self.pontuacao = 0
        self.acertos = 0

    def registrar_acerto(self, pontos):
        self.acertos += 1
        self.pontuacao += pontos

    def adicionar_pontos(self, pontos):
        self.pontuacao += pontos

    def perder_pontos(self, pontos):
        self.pontuacao -= pontos
    
        if self.pontuacao < 0:
            self.pontuacao = 0

    def consultar_pontuacao(self):
        return self.pontuacao
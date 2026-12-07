class Jogador:

    def __init__(self, nome):
        self.nome = nome
        self.pontuacao = 0  # Pontuação total acumulada
        self.acertos = 0    # Quantidade de questões acertadas

    def registrar_acerto(self, pontos):
        """Incrementa o contador de acertos e soma os pontos da questão."""
        self.acertos += 1
        self.pontuacao += pontos

    def adicionar_pontos(self, pontos):
        """Adiciona pontos avulsos à pontuação do jogador."""
        self.pontuacao += pontos

    def perder_pontos(self, pontos):
        """Subtrai pontos, garantindo que a pontuação nunca fique abaixo de zero."""
        self.pontuacao -= pontos
    
        if self.pontuacao < 0:
            self.pontuacao = 0

    def consultar_pontuacao(self):
        """Retorna a pontuação atual do jogador."""
        return self.pontuacao
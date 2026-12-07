class Quiz:

    def __init__(self, perguntas, jogador):
        self.perguntas = perguntas
        self.jogador = jogador
        self.indice_atual = 0 # Começa da primeira pergunta

    def obter_pergunta_atual(self):
        """Retorna o objeto da pergunta correspondente ao índice atual."""
        return self.perguntas[self.indice_atual]

    def responder(self, resposta):
        """Verifica se a resposta enviada está correta e atualiza os pontos do jogador."""
        pergunta = self.obter_pergunta_atual()

        if pergunta.verificar_resposta(resposta):
            self.jogador.registrar_acerto(pergunta.pontos)
            return True

        return False

    def proxima_pergunta(self):
        """Move o índice para a próxima pergunta se ainda houverem questões."""
        if self.indice_atual < len(self.perguntas) - 1:
            self.indice_atual += 1
            return True

        return False

    def quantidade_perguntas(self):
        """Retorna o número total de perguntas do quiz."""
        return len(self.perguntas)
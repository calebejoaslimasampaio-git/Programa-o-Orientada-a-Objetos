from pergunta import Pergunta


class PerguntaMultiplaEscolha(Pergunta):

    def __init__(self, enunciado, alternativas, resposta_correta, pontos=5):
        # Herda os atributos básicos da classe mãe (Pergunta) usando super()
        super().__init__(enunciado, resposta_correta, pontos)

        self.alternativas = alternativas # Lista com as opções de escolha

    def verificar_resposta(self, resposta):
        """Compara a resposta escolhida pelo usuário com a resposta correta, ignorando maiúsculas/minúsculas e espaços extras."""
        return resposta.strip().lower() == self.resposta_correta.strip().lower()
from pergunta import Pergunta

class PerguntaVerdadeiroFalso(Pergunta):

    def verificar_resposta(self, resposta):
        """Compara se a resposta escolhida ('Verdadeiro' ou 'Falso') coincide com o gabarito."""
        return resposta.strip().lower() == self.resposta_correta.strip().lower()
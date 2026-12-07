from abc import ABC, abstractmethod


class Pergunta(ABC):

    def __init__(self, enunciado, resposta_correta, pontos=5):
        self.enunciado = enunciado
        self.resposta_correta = resposta_correta
        self.pontos = pontos # Valor da pergunta em pontos

    @abstractmethod
    def verificar_resposta(self,resposta):
        """Método abstrato que deve ser implementado obrigatoriamente pelas subclasses."""
        pass
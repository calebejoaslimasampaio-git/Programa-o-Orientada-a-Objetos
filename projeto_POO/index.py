import tkinter as tk
from interface_quiz import InterfaceQuiz

# Inicializa a janela principal da aplicação gráfica
janela = tk.Tk()

# Instancia a classe principal do sistema de interface do quiz
app = InterfaceQuiz(janela)

# Inicia o loop principal de execução do Tkinter (mantém a janela aberta e interativa)
janela.mainloop()
# Importando bibliotecas
from tkinter import *
from PIL import Image, ImageTk
import speedtest
import os
import sys
import queue
import threading

# Função para obter o caminho correto dos recursos (imagens)
def resource_path(relative_path):
    """Retorna o caminho absoluto do recurso.
    - Empacotado com PyInstaller: usa a pasta temporária do executável.
    - Rodando como script: usa a pasta onde está este arquivo (.py),
      independente de onde o programa foi aberto.
    """
    if hasattr(sys, "_MEIPASS"):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)

# Cores
co0 = "#f0f3f5"  # Preta / Black
co1 = "#feffff"  # Branca / White
co2 = "#089226"  # Verde / Green
co3 = "#fc4f4f"  # Vermelha / Red
co4 = "#403d3d"  # Cinza / Gray
co5 = "#4a88e8"  # Azul / Blue

# Criando janela
janela = Tk()
janela.title("Internet Speed Test")
janela.geometry("370x200")
janela.configure(bg=co1)
janela.resizable(width=FALSE, height=FALSE)

# Dividindo a janela em 2 frames
frame_cima = Frame(janela, width=350, height=60, bg=co1)
frame_cima.grid(row=0, column=0, pady=1, padx=0, sticky=NSEW)

frame_baixo = Frame(janela, width=350, height=140, bg=co1)
frame_baixo.grid(row=1, column=0, pady=1, padx=0, sticky=NSEW)

# Configurando o frame cima
imagem = Image.open(resource_path("speed-icon.png"))
imagem = imagem.resize((50, 50))
photo_logo = ImageTk.PhotoImage(imagem)
app_logo = Label(frame_cima, height=55, image=photo_logo, compound=LEFT, padx=10, anchor="nw", font=("Ivy 16 bold"), bg=co1, fg=co3)
app_logo.place(x=20, y=-7)

app_nome = Label(frame_cima, text="Internet Speed Test", anchor=NE, font=("Ivy 16 bold"), bg=co1, fg=co4)
app_nome.place(x=75, y=5)
app_linha = Label(frame_cima, text="", width=275, anchor=NW, font=("Ivy 1"), bg=co2, fg=co1)
app_linha.place(x=5, y=40)

# --- Configurando o frame baixo ---

# Download
l_download = Label(frame_baixo, text="", anchor=NW, font=("Arial", "15", "bold"), bg=co1, fg=co2)
l_download.place(x=25, y=65)
Label(frame_baixo, text="Mbps download", anchor=NW, font=("Ivy", "10", "bold"), bg=co1, fg=co4).place(x=25, y=100)

# Imagem download
imagem_down = Image.open(resource_path("down-icon.png"))
imagem_down = imagem_down.resize((50, 50))
photo_down = ImageTk.PhotoImage(imagem_down)
Label(frame_baixo, height=60, image=photo_down, compound=LEFT, padx=10, anchor="nw", font=("Ivy 16 bold"), bg=co1, fg=co3).place(x=40, y=-5)

# Upload
l_upload = Label(frame_baixo, text="", anchor=NW, font=("Arial", "15", "bold"), bg=co1, fg=co2)
l_upload.place(x=245, y=65)
Label(frame_baixo, text="Mbps upload", anchor=NW, font=("Ivy", "10", "bold"), bg=co1, fg=co4).place(x=245, y=100)

# Imagem Upload
imagem_up = Image.open(resource_path("up-icon.png"))
imagem_up = imagem_up.resize((50, 50))
photo_up = ImageTk.PhotoImage(imagem_up)
Label(frame_baixo, height=60, image=photo_up, compound=LEFT, padx=10, anchor="nw", font=("Ivy 16 bold"), bg=co1, fg=co3).place(x=265, y=-5)

# --- Teste de velocidade ---

# Fila usada para trazer o resultado da thread para a janela
resultados = queue.Queue()

def medir_velocidade():
    """Roda em segundo plano (thread), para a janela não travar durante o teste."""
    try:
        speed = speedtest.Speedtest()
        download = speed.download() / 1024 / 1024   # bits/s -> Mbps (1024 x 1024)
        upload = speed.upload() / 1024 / 1024
        resultados.put(("ok", download, upload))
    except Exception as e:
        resultados.put(("erro", str(e)))

def verificar_resultado():
    """Roda na janela: confere a cada 100 ms se o teste já terminou."""
    try:
        resultado = resultados.get_nowait()
    except queue.Empty:
        janela.after(100, verificar_resultado)
        return

    if resultado[0] == "ok":
        l_download['text'] = f"{resultado[1]:.2f}"
        l_upload['text'] = f"{resultado[2]:.2f}"
    else:
        l_download['text'] = "Erro"
        l_upload['text'] = "Erro"

    app_botao.config(state=NORMAL)   # libera o botão de novo

# Função chamada pelo botão
def main():
    app_botao.config(state=DISABLED)   # evita clicar duas vezes durante o teste
    l_download['text'] = "Testando..."
    l_upload['text'] = "Testando..."
    threading.Thread(target=medir_velocidade, daemon=True).start()
    janela.after(100, verificar_resultado)

# Botão para iniciar o teste
app_botao = Button(frame_baixo, text="Iniciar Teste", command=main, bg=co3, fg=co1, font=("Ivy 12 bold"))
app_botao.place(x=125, y=25)

janela.mainloop()

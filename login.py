from tkinter import *
from pytube import YouTube
from moviepy.editor import AudioFileClip
from tkinter import filedialog
ventana = Tk()
ventana.title("LOGING")
ventana.geometry("300x200")

#variables
user = "usuario"
passwd = "usuario"
videos = None
#funciones
def convertir_mp4_a_mp3(archivo_mp4, archivo_mp3):
    audio = AudioFileClip(archivo_mp4)
    audio.write_audiofile(archivo_mp3)
def convertir():
    archivo_mp4 = filedialog.askopenfilename(title="Selecciona el archivo mp4")
    archivo_mp3 = filedialog.asksaveasfilename(title="Guardar como", defaultextension=".mp3")
    convertir_mp4_a_mp3(archivo_mp4, archivo_mp3)
def mostrar_progreso(stream, chunk, bytes_remaining):
    total_size = stream.filesize
    bytes_downloaded = total_size - bytes_remaining
    percentage = int(bytes_downloaded / total_size * 100)
    progreso['text'] = f"Descargando: {percentage}%"
def descargarYT ():
    enlace=videos.get()
    video = YouTube(enlace, on_progress_callback=mostrar_progreso)
    descarga = video.streams.get_highest_resolution()
    descarga.download()
def asd ():
    global videos
    global progreso
    ventana_nueva1 = Toplevel()
    ventana_nueva1.title("Descargador de yt")
    ventana_nueva1.geometry("300x200")
    etiqueta2 = Label(ventana_nueva1, text = "Inserte una URL de youtube para descargar el video")
    etiqueta2.grid(row = 0, column = 1)
    videos = Entry(ventana_nueva1)
    videos.grid(row = 1, column = 1)
    boton3 = Button(ventana_nueva1, text = "Descargar", command = descargarYT)
    boton3.grid(row = 3, column = 1)
    progreso = Label(ventana_nueva1, text = "Descargando: 0%")
    progreso.grid(row = 4, column = 1)
def ENTRAR ():
    ventana_nueva = Toplevel()
    ventana_nueva.title("Sistema")
    ventana_nueva.geometry("300x200")
    etiqueta = Label(ventana_nueva,text = "Bienvenido al sistema Usuario administrador")
    etiqueta.grid(row = 0, column = 0)
    etiqueta1 = Label(ventana_nueva,text = "¿Qué deseas hacer?")
    etiqueta1.grid(row = 1, column = 0)
    boton2 = Button(ventana_nueva, text = "Descargador de youtube", command = asd)
    boton2.grid(row = 3, column = 0)
    boton4 = Button(ventana_nueva, text = "Convertidor a mp3", command = convertir)
    boton4.grid(row = 4, column = 0)
def ENTRADA ():
    if entradaUsuario.get() == "usuario" and entradaContraseña.get() == "usuario":
        ENTRAR()

#creacion del login
#usuario
Usuario = Label(text = "Escriba su usuario:")
entradaUsuario = Entry(ventana)
Usuario.grid(row = 0, column = 0)
entradaUsuario.grid(row = 1, column = 0)
#contraseña
Contraseña = Label(text = "Escriba su contraseña:")
entradaContraseña = Entry(ventana)
Contraseña.grid(row = 0, column = 1)
entradaContraseña.grid(row = 1, column = 1)
#boton
boton1 = Button(ventana, text = "Entrar", command = ENTRADA)
boton1.grid(row = 2, column = 0)
ventana.mainloop()
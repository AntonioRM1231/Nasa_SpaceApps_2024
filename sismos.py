import tkinter as tk 
import numpy as np
from tkinter import filedialog
from PIL import Image, ImageTk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

#Función para cambiar imagenes 
def btn_luna_function():
    # if seleccion.get() == "Luna":
    #     imagen = Image.open("imagenes\luna.png") #Ruta de la imagen de la Luna
    # else:
    #     imagen = Image.open("imagenes\marte.png")#Ruta de la imagen de  Marte
    imagen = Image.open("imagenes\luna.png") #Ruta de la imagen de la Luna
    imagen = imagen.resize((200,200)) #Redimiensionar la imagen 
    photo = ImageTk.PhotoImage(imagen)

    label_imagen.config(image=photo)
    label_imagen.image = photo

    carpeta_inicial = "space_apps_2024_seismic_detection\space_apps_2024_seismic_detection\data\lunar"  # Cambia a la ruta de tu carpeta específica

    # Abrir la ventana para seleccionar un archivo CSV
    archivo_seleccionado = filedialog.askopenfilename(initialdir=carpeta_inicial, title="Selecciona un archivo CSV",filetypes=[("Archivos CSV", "*.csv")])
    # Si se seleccionó un archivo, mostrar su nombre
    if archivo_seleccionado:
        nombre_archivo = archivo_seleccionado.split('/')[-1]  # Obtener solo el nombre del archivo
        seleccion=f"Archivo seleccionado: {nombre_archivo}"
        print(seleccion)



def btn_marte_function():
    imagen = Image.open("imagenes\marte.png") #Ruta de la imagen de la Luna
    imagen = imagen.resize((200,200)) #Redimiensionar la imagen 
    photo = ImageTk.PhotoImage(imagen)

    label_imagen.config(image=photo)
    label_imagen.image = photo
    carpeta_inicial = "space_apps_2024_seismic_detection\space_apps_2024_seismic_detection\data\mars"  # Cambia a la ruta de tu carpeta específica

    # Abrir la ventana para seleccionar un archivo CSV
    archivo_seleccionado = filedialog.askopenfilename(initialdir=carpeta_inicial, title="Selecciona un archivo CSV",filetypes=[("Archivos CSV", "*.csv")])
    # Si se seleccionó un archivo, mostrar su nombre
    if archivo_seleccionado:
        nombre_archivo = archivo_seleccionado.split('/')[-1]  # Obtener solo el nombre del archivo
        seleccion=f"Archivo seleccionado: {nombre_archivo}"
        print(seleccion)


#Creacion de la aplicación 
app = tk.Tk()

app.title("Sismos - Hypernova Aerospace")

#Configuración de la ventana 
screen_width =  app.winfo_screenwidth()
screen_height = app.winfo_screenheight()
app.geometry(f"{screen_width}x{screen_height}")
app.iconbitmap("imagenes\logo.ico")
app.configure(bg="white")

#Variable de selección
seleccion = tk.StringVar(value="")

#Label principal 
imagen_logo = Image.open("imagenes\logo2.jpg")
imagen_logo = imagen_logo.resize((200,70))
photo_logo = ImageTk.PhotoImage(imagen_logo)
label_logo = tk.Label(app, image=photo_logo)
label_logo.pack()

label_titulo = tk.Label(app,text="Sistema de detección de sismos", font=("verdana", 20), fg="purple3",bg="white")
label_titulo.pack()
#Frame de selección
frame_selection = tk.Frame(app)
frame_selection.configure(bg="white")
btn_luna=tk.Button(frame_selection, text="Luna",bg="purple4",activebackground="MediumPurple",activeforeground="snow",width=20,height=1, relief='flat',cursor='hand2',font=("verdana", 12), fg="snow",command=btn_luna_function)
btn_luna.pack(pady=20)

btn_marte=tk.Button(frame_selection, text="Marte",bg="purple4",activebackground="MediumPurple",activeforeground="snow",width=20,height=1,relief='flat', cursor='hand2',font=("verdana", 12), fg="snow",command=btn_marte_function)
btn_marte.pack(pady=20)

""" radio_luna = tk.Radiobutton(frame_selection, text="Luna",variable=seleccion, value="Luna", command=actualizar_imagen)
radio_luna.grid(row=0, column=0)

radio_marte = tk.Radiobutton(frame_selection, text="Marte", variable=seleccion, value="Marte", command=actualizar_imagen)
radio_marte.grid(row=1, column=0) """
frame_selection.pack(pady=20)

#Imagen por defecto
imagen_ini = Image.open("imagenes\luna.png")
imagen_ini = imagen_ini.resize((150,150))
photo_ini = ImageTk.PhotoImage(imagen_ini)
label_imagen = tk.Label(app, image=photo_ini)
label_imagen.configure(bg="white")
label_imagen.pack()

#Figura 1
tiempo = np.linspace(0, 1, 1000)  # Tiempo de 0 a 1 segundo
amplitud = np.sin(2 * np.pi * 50 * tiempo) + np.random.normal(0, 0.5, tiempo.shape)

fig1, ax1 = plt.subplots(figsize=(4, 2))
ax1.plot(tiempo, amplitud)  # Datos de ejemplo
ax1.set_title("Señal de tiempo")
ax1.set_xlabel("Tiempo (s)")
ax1.set_ylabel("Amplitud")

#Figura 2
fig2, ax2 = plt.subplots(figsize=(4, 2))
Pxx, freqs, bins, im = ax2.specgram(amplitud, NFFT=256, Fs=1000, noverlap=128, cmap='viridis')
ax2.set_title("Espectrograma")
ax2.set_xlabel("Tiempo (s)")
ax2.set_ylabel("Frecuencia (Hz)")



#Frame para contener las graficas 
frame_graficas = tk.Frame(app)
#frame_graficas.configure(bg="black")
#Canvas 1
canvas1 = FigureCanvasTkAgg(fig1, master=frame_graficas)
canvas1.draw()
canvas1.get_tk_widget().grid(row=0, column=0)
#Canvas 2
canvas2 = FigureCanvasTkAgg(fig2, master=frame_graficas)
canvas2.draw()
canvas2.get_tk_widget().grid(row=0, column=20)
frame_graficas.pack(pady=20)

app.mainloop()
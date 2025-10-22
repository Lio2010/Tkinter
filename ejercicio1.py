import tkinter as tk

ventana = tk.Tk()
ventana.title("AppTK")
ventana.geometry("250x400")
ventana.resizable(False,False)

frame1 = tk.Frame(ventana,bg="blue",width= 300 ,height=500,bd=5 ,relief="ridge")
frame1.pack()

etiqueta = tk.Label(frame1,text="ingresa nombre de usuario",bg="gold")
etiqueta.pack(pady=10)
ingreso_usuario = tk.Entry(frame1)
ingreso_usuario.pack()

etiqueta = tk.Label(frame1,text="ingresa conteraseña",bg="gold")
etiqueta.pack(pady=10)
ingreso_contrasenia = tk.Entry(frame1)
ingreso_contrasenia.pack(pady=10)

usuario_correcto = "Lio2010"
contrasena_correcta= "12345"
def InicioDeSesion ():
    usuario = ingreso_usuario.get()
    contrasena = ingreso_contrasenia.get()

    if usuario == usuario_correcto and contrasena == contrasena_correcta:
        segunda_etiqueta.config(text=f"Inicio de Sesion Exitoso.", bg="green")
    else:
        segunda_etiqueta.config(text=f"Contrasena o Usuario Incorrecto.", bg="red")
    
boton = tk.Button(ventana, text="Iniciar Sesion", bg="gold", command= InicioDeSesion)
boton.pack()
segunda_etiqueta = tk.Label(ventana)
segunda_etiqueta.pack()
    





ventana.mainloop()

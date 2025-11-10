from customtkinter import * #unica libreria importada es customtkinter

from frameMain import frameMain #frame donde esta ubicado el frontend


class app(CTk):
    def __init__(self): #configuracion de la ventana
        super().__init__()
        self.fuente = ("Times New Roman", 40) 
        self.title("Tokenizador")
        self.state('zoomed')
        self.resizable(width=False, height=False)

    
        self.frameMain = frameMain(self)

        self.frameMain.place(relx = 0.005, rely = 0.005, relwidth= 0.99 , relheight= 0.99) 

    def iniciar(self):
        
        self.mainloop()


if __name__ == "__main__":
    app().iniciar()
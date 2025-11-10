from customtkinter import *
import tkinter as tk
from tkinter import filedialog
import tokenizador  # modulo del backend

class frameMain(CTkFrame): 
    def __init__(self,Main):
        super().__init__(Main)
        self.Main = Main
        self.tokens = []
        self.configure(fg_color = "#fff")
        
        #Ctkbox
        self.Caracter = CTkTextbox( #textbox donde apareceran los caracteres individuales
            master = self,
			fg_color = "WHITE",
			font = ("Times New Roman", 30) ,
			text_color = "BLACK",
            wrap = "word",
            border_width= 1,
            border_color="BLACK")
        
        self.Tokenizacion = CTkTextbox( 
            #textbox donde los caracteres seran reunidos en grupos para crear tokens
            master = self,
			fg_color = "WHITE",
			font = ("Times New Roman", 30) ,
			text_color = "BLACK",
            wrap = "word",
            border_width= 1,
            border_color="BLACK")
        
        self.Token = CTkTextbox(
            #textbox donde se mostraran los tokens ya separados
            master = self,
			fg_color = "WHITE",
			font = ("Times New Roman", 30) ,
			text_color = "BLACK",
            wrap = "word",
            border_width= 1,
            border_color="BLACK")
        self.Tipo = CTkTextbox(
            #texbox donde se mostraran los tipos de los tokens anteriores
            master = self,
			fg_color = "WHITE",
			font = ("Times New Roman", 30) ,
			text_color = "BLACK",
            wrap = "word",
            border_width= 1,
            border_color="BLACK")
        
        self.entrada = CTkTextbox(
            #textbox donde sera introducido el texto a tokenizar
            master= self,
            corner_radius=17,
            fg_color="GREY",
            border_color="BLACK",
            font=Main.fuente,
            text_color="WHITE")
        
        #LABELS decorativos
        self.labelCaracter = CTkLabel(  
            master= self,
            text="Carac\nter",
            fg_color="GREY",
            text_color="WHITE",
            font=("Times New Roman", 30)
            )
        self.labelTokenizacion = CTkLabel(  
            master= self,
            text="Tokenización",
            fg_color="GREY",
            text_color="WHITE",
            font=("Times New Roman", 30)
            )
        self.labelToken = CTkLabel(  
            master= self,
            text="Token",
            fg_color="GREY",
            text_color="WHITE",
            font=("Times New Roman", 30)
            )
        self.labelTipo = CTkLabel(  
            master= self,
            text="Tipo",
            fg_color="GREY",
            text_color="WHITE",
            font=("Times New Roman", 30)
            )
        

        #botones

        self.botonTokenizar = CTkButton(
            #boton para tokenizar un texto ingresado manualmente en el campo de texto superior 
            master=self,
            text="Tokenizar",
            fg_color="GREY",
            text_color="WHITE",
            font=Main.fuente,
            border_color="BLACK",
            border_width=1,
            corner_radius= 100,
            command=  self.Tokenizar
        )
        self.botonArchivo = CTkButton(
            #boton para tokenizar un texto extraido de un archivo de texto
            master=self,
            text="Abrir un\nArchivo\nde texto",
            fg_color="GREY",
            text_color="WHITE",
            font=Main.fuente,
            border_color="BLACK",
            border_width=1,
            corner_radius= 100,
            command=  self.Archivo
        )
        #places
        self.labelCaracter.place(
            relx=0.029, rely=0.511,
            relwidth=0.055 , relheight=0.102,
            anchor=CENTER
        )
        self.labelTokenizacion.place(
            relx=0.215, rely=0.511,
            relwidth=0.315 , relheight=0.102,
            anchor=CENTER
        )
        self.labelToken.place(
            relx=0.532, rely=0.511,
            relwidth=0.315 , relheight=0.102,
            anchor=CENTER
        )
        self.labelTipo.place(
            relx=0.845, rely=0.511,
            relwidth=0.31 , relheight=0.102,
            anchor=CENTER
        )
        self.entrada.place(
            relx=0.418, rely=0.23, 
			relwidth=0.83, relheight=0.46,
			anchor=CENTER
        )

        self.botonTokenizar.place(
            relx=0.91, rely=0.05, 
			relwidth=0.15, relheight=0.1,
			anchor=CENTER
        )
        self.botonArchivo.place(
            relx=0.91, rely=0.2, 
			relwidth=0.15, relheight=0.2,
			anchor=CENTER
        )

        #funciones


    def Tokenizar(self):
        self.String = self.entrada.get(0.0 , END) #obtiene el texto del texbox
        self.tokens= tokenizador.tokenizar(self.String)
        valido, mensaje = tokenizador.verificar_delimitadores(self.tokens)
        validoComillas, mensajeComillas = tokenizador.verificar_comillas(self.String)
        if validoComillas:
            if valido:
                errores_control = tokenizador.verificar_estructuras_control(self.tokens)
                if not errores_control:
                    #se forzan los texbox para que esten habilitados para edicion
                    self.Caracter.configure(state=NORMAL)
                    self.Tokenizacion.configure(state=NORMAL)
                    self.Token.configure(state=NORMAL)
                    self.Tipo.configure(state=NORMAL)

                    #se borra cualquier texto residual
                    self.Caracter.delete(1.0,END)
                    self.Tokenizacion.delete(1.0,END)
                    self.Token.delete(1.0,END)
                    self.Tipo.delete(1.0,END)
                
                    #toma los caracteres del texto y los ingresa en el primer textbox        
                    self.caracteres = [caracter + "\n" for caracter in self.String]
                    self.StringCaracteres = ""
                    for caracter in self.caracteres:
                        self.StringCaracteres += caracter
                    self.Caracter.insert(0.0, self.StringCaracteres)


                    #inserta el proceso de tokenizacion en el segundo textbox
                    self.Tokenizacion.insert(0.0, tokenizador.escrituraGradual(self.String) )

                    #inserta los tokens ya separados en el tercer textbox
                    tokens = ""
                    for token in self.tokens:
                        tokens += token + "\n"
                    self.Token.insert(0.0 , tokens)

                    #inserta los tipos de cada token en el ultimo textbox
                    
                    tipos = ""
                    for token in self.tokens:
                        tipos+= tokenizador.clasificar_token(token) + "\n"
                    self.Tipo.insert(0.0, tipos)


                    #se desabilita la edicion de los textbox
                    self.Caracter.configure(state=DISABLED)
                    self.Tokenizacion.configure(state=DISABLED)
                    self.Token.configure(state=DISABLED)
                    self.Tipo.configure(state=DISABLED)
                    


                    #los textbox "aparecen" en la pantalla con la informacion en ellos
                
                    self.Caracter.place(
                        relx=0.029, rely=0.778,
                        relwidth=0.055 , relheight=0.44,
                        anchor=CENTER
                    )
                    self.Tokenizacion.place(
                        relx=0.217, rely=0.778,
                        relwidth=0.315 , relheight=0.44,
                        anchor=CENTER
                    )
                    self.Token.place(
                        relx=0.532, rely=0.778,
                        relwidth=0.315 , relheight=0.44,
                        anchor=CENTER
                    )
                    self.Tipo.place(
                        relx=0.8445, rely=0.778,
                        relwidth=0.31 , relheight=0.44,
                        anchor=CENTER
                    )
                    tokenizador.arbol, tokenizador.bloques = tokenizador.construir_arbol_jerarquico(self.tokens)
                    tokenizador.arbol.mostrar()
                    tokenizador.mostrar_arbol_ctk(tokenizador.arbol)

                else:
                    root = tk.Tk()
                    root.withdraw()
                    tk.messagebox.showerror("Error de estructura de control")
                    root.destroy()
            
            else:
                root= tk.Tk()
                root.withdraw()
                tk.messagebox.showerror("Error de delimitadores", mensaje)
        else:
            root= tk.Tk()
            root.withdraw()
            tk.messagebox.showerror("Error de comillas", mensajeComillas)
  


    def Archivo(self):
        #borra cualquier texto que pudiera haber en el campo de entrada para no confundir al usuario
        self.entrada.delete(1.0, END)
        #toma el texto de un archivo de texto elegido por el usuario 
        self.String = tokenizador.cargar_archivo()
        self.tokens= tokenizador.tokenizar(self.String)
        valido, mensaje = tokenizador.verificar_delimitadores(self.tokens)
        validoComillas, mensajeComillas = tokenizador.verificar_comillas(self.String)
        if validoComillas:
            if valido:
                errores_control = tokenizador.verificar_estructuras_control(self.tokens)
                if not errores_control:
                    #el resto del codigo sigue con la misma estructura de la funcion Tokenizar()
                    self.Caracter.configure(state=NORMAL)
                    self.Tokenizacion.configure(state=NORMAL)
                    self.Token.configure(state=NORMAL)
                    self.Tipo.configure(state=NORMAL)

                    self.Caracter.delete(1.0,END)
                    self.Tokenizacion.delete(1.0,END)
                    self.Token.delete(1.0,END)
                    self.Tipo.delete(1.0,END)

                    self.caracteres = [caracter + "\n" for caracter in self.String]
                    self.StringCaracteres = ""
                    for caracter in self.caracteres:
                        self.StringCaracteres += caracter
                    self.Caracter.insert(0.0, self.StringCaracteres)

                    self.Tokenizacion.insert(0.0, tokenizador.escrituraGradual(self.String) )

                    tokens = ""
                    for token in self.tokens:
                        tokens += token + "\n"
                    self.Token.insert(0.0 , tokens)

                    
                    tipos = ""
                    for token in self.tokens:
                        tipos+= tokenizador.clasificar_token(token) + "\n"
                    self.Tipo.insert(0.0, tipos)



                    self.Caracter.configure(state=DISABLED)
                    self.Tokenizacion.configure(state=DISABLED)
                    self.Token.configure(state=DISABLED)
                    self.Tipo.configure(state=DISABLED)
                    
                    

                    self.Caracter.place(
                        relx=0.029, rely=0.778,
                        relwidth=0.055 , relheight=0.44,
                        anchor=CENTER
                    )
                    self.Tokenizacion.place(
                        relx=0.217, rely=0.778,
                        relwidth=0.315 , relheight=0.44,
                        anchor=CENTER
                    )
                    self.Token.place(
                        relx=0.532, rely=0.778,
                        relwidth=0.315 , relheight=0.44,
                        anchor=CENTER
                    )
                    self.Tipo.place(
                        relx=0.8445, rely=0.778,
                        relwidth=0.31 , relheight=0.44,
                        anchor=CENTER
                    )
                    tokenizador.arbol, tokenizador.bloques = tokenizador.construir_arbol_jerarquico(self.tokens)
                    tokenizador.arbol.mostrar()
                    tokenizador.mostrar_arbol_ctk(tokenizador.arbol)

                else:
                    root = tk.Tk()
                    root.withdraw()
                    tk.messagebox.showerror("Error de estructura de control")
                    root.destroy()
            
            else:
                root= tk.Tk()
                root.withdraw()
                tk.messagebox.showerror("Error de delimitadores", mensaje)
        else:
            root= tk.Tk()
            root.withdraw()
            tk.messagebox.showerror("Error de Comillas", mensajeComillas)
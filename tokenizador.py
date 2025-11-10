import tkinter as tk
from tkinter import filedialog
import customtkinter as ctk

NODE_H_MARGIN = 24
NODE_V_MARGIN = 12
SIBLING_GAP   = 48
LEVEL_GAP     = 110
FONT          = ("Arial", 10)
# === Definiciones de tokens ===
espacios = {' ': 'espacio', '\n': 'salto_de_linea', '\t': 'tabulacion'}
separadores = ['(', ')', ',', ':', '.', '[', ']', '{', '}', ';']
operadores_aritmeticos = ['+', '-', '*', '/', '%', '=', '==', '!=', '<', '>', '<=', '>=']
operadores_logicos = ['&&', '||', '!']
funciones_matematicas = [
    'sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'log', 'log10', 'exp', 'sqrt', 'pow', 'abs', 'ceil', 'floor', 'round'
]
comandos_especiales = [
    'if', 'else', 'for', 'while', 'do', 'switch', 'case', 'default', 'break', 'continue', 'return', 'goto',
    'int', 'float', 'double', 'char', 'void', 'bool', 'long', 'short', 'signed', 'unsigned', "string",
    'struct', 'class', 'public', 'private', 'protected', 'virtual', 'static', 'const', 'enum', 'union', 'typedef',
    'namespace', 'using', 'try', 'catch', 'throw', 'new', 'delete', 'this', 'sizeof', 'include', 'define', 'nullptr',
    'true', 'false', "cout", "cin", "endl"
]

# === Funciones auxiliares ===
def cargar_archivo():
    root = tk.Tk()
    root.withdraw()
    ruta_archivo = filedialog.askopenfilename(
        title="Selecciona un archivo de texto",
        filetypes=[("Archivos de texto", "*.txt")]
    )
    if ruta_archivo:
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            return archivo.read()
    return ""

def is_numero(token):
    try:
        int(token)
        return True
    except ValueError:
        return False

def es_decimal_con_coma(token):
    if ',' in token:
        partes = token.split(',')
        if len(partes) == 2 and partes[0].isdigit() and partes[1].isdigit():
            return True
    return False

def is_alfa(token):
    return (token.isidentifier() and not is_numero(token)) or (
        token and (token[0].isalpha() or token[0] == '_') and all(c.isalnum() or c == '_' for c in token)
    )

def es_cadena_texto(token):
    return (
        (len(token) >= 2 and token[0] == '"' and token[-1] == '"') or
        (len(token) >= 2 and token[0] == "'" and token[-1] == "'")
    )

def verificar_delimitadores(tokens):
    pila = []
    pares = {')': '(', '}': '{', ']': '['}
    for token in tokens:
        if token in pares.values():
            pila.append(token)
        elif token in pares:
            if not pila or pila[-1] != pares[token]:
                return False, f"Delimitador sin apertura para: {token}"
            pila.pop()
    if pila:
        return False, f"Delimitador sin cierre para: {pila[-1]}"
    return True, ""

def verificar_comillas(texto):
    # Pares de comillas a verificar
    comillas_pares = {
        '"': '"',
        "'": "'",
        "“": "”",
        "”": "“"  # para cubrir casos desbalanceados
    }
    
    pila = []
    
    for i, char in enumerate(texto):
        if char in comillas_pares:
            # Si la pila está vacía o la última no corresponde, abrimos
            if not pila or comillas_pares[char] != pila[-1]:
                pila.append(char)
            else:
                # Cerramos la última comilla
                pila.pop()
    
    if pila:
        return False, f"Error: hay comillas sin cerrar"
    else:
        return True, ""



def verificar_estructuras_control(tokens):
    i = 0
    errores = []

    while i < len(tokens):
        token = tokens[i]

        if token in ['if', 'while', 'switch']:
            if i + 1 >= len(tokens) or tokens[i + 1] != '(':
                errores.append(f"Error en '{token}': falta '(' después de la palabra clave.")
            else:
                # Buscar cierre de paréntesis
                j = i + 1
                nivel = 0
                while j < len(tokens):
                    if tokens[j] == '(':
                        nivel += 1
                    elif tokens[j] == ')':
                        nivel -= 1
                        if nivel == 0:
                            break
                    j += 1
                if nivel != 0:
                    errores.append(f"Error en '{token}': paréntesis no balanceados.")
                i = j

        elif token == 'for':
            if i + 1 >= len(tokens) or tokens[i + 1] != '(':
                errores.append("Error en 'for': falta '(' después de la palabra clave.")
            else:
                j = i + 1
                nivel = 0
                punto_y_coma = 0
                while j < len(tokens):
                    if tokens[j] == '(':
                        nivel += 1
                    elif tokens[j] == ')':
                        nivel -= 1
                        if nivel == 0:
                            break
                    elif tokens[j] == ';':
                        punto_y_coma += 1
                    j += 1
                if nivel != 0:
                    errores.append("Error en 'for': paréntesis no balanceados.")
                elif punto_y_coma != 2:
                    errores.append("Error en 'for': debe contener 2 ';' dentro de los paréntesis.")
                i = j

        i += 1

    return errores


# === Tokenizador ===
def tokenizar(codigo):
    tokens = []
    token_actual = ''
    i = 0
    while i < len(codigo):
        char = codigo[i]

        

        if char in [' ', '\n', '\t']:
            if token_actual:
                tokens.append(token_actual)
                token_actual = ''
            tokens.append(char)
            i += 1
            continue

        if char in separadores:
            if char == ',' and i > 0 and i < len(codigo) - 1:
                if codigo[i - 1].isdigit() and codigo[i + 1].isdigit():
                    token_actual += char
                    i += 1
                    continue
            if token_actual:
                tokens.append(token_actual)
                token_actual = ''
            tokens.append(char)
            i += 1
            continue

        if not char.isalnum():
            operador_encontrado = False
            for op in sorted(operadores_aritmeticos + operadores_logicos, key=len, reverse=True):
                if codigo.startswith(op, i):
                    if token_actual:
                        tokens.append(token_actual)
                        token_actual = ''
                    tokens.append(op)
                    i += len(op)
                    operador_encontrado = True
                    break
            if operador_encontrado:
                continue

        token_actual += char
        i += 1

    if token_actual:
        tokens.append(token_actual)

    return [t for t in tokens if t not in [' ', '\t'] or es_cadena_texto(t)]

# === Clasificador de tokens ===
def clasificar_token(token):
    if token in espacios:
        return espacios[token]
    elif token in separadores:
        return 'separador'
    elif token in operadores_aritmeticos:
        return 'operador_aritmetico'
    elif token in operadores_logicos:
        return 'operador_logico'
    elif token in funciones_matematicas:
        return 'funcion_matematica'
    elif token in comandos_especiales:
        return 'comando_especial'
    elif es_decimal_con_coma(token):
        return 'numero_decimal'
    elif token.isdigit():
        return 'numero_entero'
    elif es_cadena_texto(token):
        return 'cadena_texto'
    elif is_alfa(token):
        return 'identificador'
    else:
        return 'simbolo'

# === Escritura gradual para frontend ===
def escrituraGradual(texto):
    resultado = ""
    tokens = tokenizar(texto)
    for token in tokens:
        for j in range(1, len(token) + 1):
            resultado += token[:j] + "\n"
    return resultado

# === Árbol sintáctico ===
class NodoSintactico:
    def __init__(self, tipo, valor):
        self.tipo = tipo
        self.valor = valor
        self.hijos = []
        

    def agregar_hijo(self, hijo):
        self.hijos.append(hijo)

    def mostrar(self, nivel=0):
        print("  " * nivel + f"{self.tipo.upper()}: {self.valor}")
        for hijo in self.hijos:
            hijo.mostrar(nivel + 1)

def medir_nodo(canvas, nodo):
    if hasattr(nodo, "_size_cache"):
        return nodo._size_cache

    texto = f"{nodo.tipo}\n{nodo.valor}"
    temp_id = canvas.create_text(0, 0, text=texto, font=FONT, anchor="nw", justify="center")
    x0, y0, x1, y1 = canvas.bbox(temp_id)
    canvas.delete(temp_id)

    w = (x1 - x0) + NODE_H_MARGIN
    h = (y1 - y0) + NODE_V_MARGIN

    nodo._size_cache = (w, h)
    return w, h

def calcular_ancho_subarbol(canvas, nodo):
    w_node, _ = medir_nodo(canvas, nodo)

    if not nodo.hijos:
        # Al menos el ancho del propio nodo
        return w_node

    # Suma de anchos de los subárboles hijos + espacios entre hermanos
    hijos_anchos = [calcular_ancho_subarbol(canvas, h) for h in nodo.hijos]
    total_hijos = sum(hijos_anchos) + SIBLING_GAP * (len(hijos_anchos) - 1)

    # El subárbol debe ser al menos tan ancho como el nodo
    return max(w_node, total_hijos)

def dibujar_subarbol(canvas, nodo, x_center, y):
    """
    Dibuja el nodo centrado en (x_center, y) y distribuye a los hijos debajo,
    retornando (x_min, x_max, y_max) del área ocupada.
    """
    w_node, h_node = medir_nodo(canvas, nodo)

    # Óvalo y texto
    x0 = x_center - w_node // 2
    y0 = y - h_node // 2
    x1 = x_center + w_node // 2
    y1 = y + h_node // 2

    canvas.create_oval(x0, y0, x1, y1, fill="#6fa8dc", outline="black")
    canvas.create_text(x_center, y, text=f"{nodo.tipo}\n{nodo.valor}",
                       font=FONT, fill="white", justify="center")

    # Sin hijos: bounds del nodo
    if not nodo.hijos:
        return x0, x1, y1

    # Distribución de hijos
    hijos_anchos = [calcular_ancho_subarbol(canvas, h) for h in nodo.hijos]
    total_hijos = sum(hijos_anchos) + SIBLING_GAP * (len(hijos_anchos) - 1)

    # El bloque de hijos se centra bajo el padre
    x_left = x_center - total_hijos // 2
    cursor = x_left

    y_hijo = y + LEVEL_GAP
    x_min, x_max = x0, x1
    y_max = y1

    for hijo, ancho_hijo in zip(nodo.hijos, hijos_anchos):
        cx = cursor + ancho_hijo // 2

        # Línea de conexión: desde borde inferior del padre al borde superior del hijo
        w_child, h_child = medir_nodo(canvas, hijo)
        child_top_y = y_hijo - h_child // 2
        canvas.create_line(x_center, y1, cx, child_top_y, arrow="last")

        # Dibujo recursivo del hijo
        hx0, hx1, hy1 = dibujar_subarbol(canvas, hijo, cx, y_hijo)

        # Actualizar límites
        x_min = min(x_min, hx0)
        x_max = max(x_max, hx1)
        y_max = max(y_max, hy1)

        cursor += ancho_hijo + SIBLING_GAP

    return x_min, x_max, y_max

def dibujar_arbol(canvas, raiz, x_inicial=600, y_inicial=80):
    """
    Calcula el ancho del subárbol y dibuja el árbol completo.
    Ajusta el scrollregion automáticamente para que no se corte nada.
    """
    # Precalcular ancho total (opcional, útil para centrar correctamente)
    _ = calcular_ancho_subarbol(canvas, raiz)

    # Dibujar
    x0, x1, y1 = dibujar_subarbol(canvas, raiz, x_inicial, y_inicial)

    # Ajuste del scrollregion al contenido dibujado (con margen extra)
    canvas.update_idletasks()
    bx0, by0, bx1, by1 = canvas.bbox("all")
    margin = 60
    canvas.config(scrollregion=(min(bx0, x0) - margin,
                                min(by0, y_inicial - 100) - margin,
                                max(bx1, x1) + margin,
                                max(by1, y1) + margin))

def mostrar_arbol_ctk(arbol):
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    root = ctk.CTk()
    root.title("Árbol Sintáctico")

    frame = ctk.CTkFrame(root)
    frame.pack(fill="both", expand=True)

    canvas = ctk.CTkCanvas(frame, width=1000, height=700, bg="white")
    canvas.pack(side="left", fill="both", expand=True)

    vbar = ctk.CTkScrollbar(frame, orientation="vertical", command=canvas.yview)
    vbar.pack(side="right", fill="y")
    hbar = ctk.CTkScrollbar(root, orientation="horizontal", command=canvas.xview)
    hbar.pack(side="bottom", fill="x")

    canvas.configure(yscrollcommand=vbar.set, xscrollcommand=hbar.set)

    # Dibujar árbol
    dibujar_arbol(canvas, arbol, x_inicial=700, y_inicial=80)

    root.mainloop()
def construir_arbol_jerarquico(tokens):
    raiz = NodoSintactico("programa", "inicio")
    pila = [raiz]
    bloques_detectados = []
    i = 0
    while i < len(tokens):
        token = tokens[i]
        tipo = clasificar_token(token)

        # Detectar estructuras de control
        if token in ['if', 'while', 'for', 'switch']:
            bloque_control = NodoSintactico("bloque_control", token)
            pila[-1].agregar_hijo(bloque_control)
            pila.append(bloque_control)
            bloques_detectados.append(bloque_control)

            # Verificar si el siguiente token es '{'
            if i + 1 < len(tokens) and tokens[i + 1] == '{':
                bloque = NodoSintactico("bloque", "{")
                bloque_control.agregar_hijo(bloque)
                pila.append(bloque)
                bloques_detectados.append(bloque)
                i += 1  # saltar la llave

        elif tipo == 'comando_especial' and token == 'return':
            valor = token
            j = i + 1
            while j < len(tokens) and tokens[j] != ';':
                valor += ' ' + tokens[j]
                j += 1
            nodo = NodoSintactico("return", valor)
            pila[-1].agregar_hijo(nodo)
            i = j

        elif tipo == 'comando_especial' and token in ['int', 'float', 'double', 'char', 'bool', 'void']:
            if i + 2 < len(tokens) and tokens[i + 2] == '(':
                nombre_funcion = tokens[i + 1]
                nodo_funcion = NodoSintactico("funcion", nombre_funcion)
                pila[-1].agregar_hijo(nodo_funcion)
                pila.append(nodo_funcion)
                bloques_detectados.append(nodo_funcion)

        elif token == '{':
            bloque = NodoSintactico("bloque", "{")
            pila[-1].agregar_hijo(bloque)
            pila.append(bloque)
            bloques_detectados.append(bloque)

        elif token == '}':
            if len(pila) > 1:
                pila.pop()
            else:
                print("Error: cierre de bloque sin apertura")

        else:
            nodo = NodoSintactico(tipo, token)
            pila[-1].agregar_hijo(nodo)

        i += 1

    return raiz, bloques_detectados

if __name__ == "__main__":
    codigo = cargar_archivo()
    if not codigo:
        exit()

    tokens = tokenizar(codigo)
    valido, mensaje = verificar_delimitadores(tokens)
    if not valido:
        root = tk.Tk()
        root.withdraw()
        tk.messagebox.showerror("Error de delimitadores", mensaje)
        root.destroy()
    else:
        errores_control = verificar_estructuras_control(tokens)
        if errores_control:
            root = tk.Tk()
            root.withdraw()
            for err in errores_control:
                tk.messagebox.showerror("Error de estructura de control", err)
            root.destroy()

        else:
            print("\nÁrbol sintáctico completo:")
            arbol, bloques = construir_arbol_jerarquico(tokens)
            arbol.mostrar()
            mostrar_arbol_ctk(arbol)

   
    




"""texto = cargar_archivo()
print(texto)

print("Tokens y Clasificación:\n")
tokens = tokenizar(texto)
for token in tokens:
    tipo = clasificar_token(token)
    print(f"Token: '{token}' - Tipo: {tipo}")

print("\nEscritura Gradual:\n")
print(escrituraGradual(texto))
"""






    


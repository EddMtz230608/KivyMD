from kivymd.app import MDApp
from kivy.lang import Builder
import sqlite3
from tabulate import tabulate


def obtener_categoria(edad):
    if edad < 13: return "Niño/a"
    elif edad < 18: return "Adolescente"
    elif edad < 65: return "Adulto/a"
    else: return "Adulto/a Mayor"

def guardar_en_db(nombre, edad, categoria):
    try:
        conn = sqlite3.connect("usuarios.db")
        cursor = conn.cursor()
        cursor.execute('INSERT INTO usuarios (nombre, edad, categoria) VALUES (?, ?, ?)', (nombre, edad, categoria))
        conn.commit()
        conn.close()
        return True
    except:
        return False

KV = '''
MDScreen:
    MDBoxLayout:
        orientation: 'vertical'
        padding: "20dp"
        spacing: "20dp"

        MDTopAppBar:
            title: "Registro (Salida en CMD)"

        MDTextField:
            id: nombre_input
            hint_text: "Nombre"

        MDTextField:
            id: edad_input
            hint_text: "Edad"
            input_filter: "int"

        MDRaisedButton:
            text: "GUARDAR Y VER EN CMD"
            pos_hint: {"center_x": .5}
            on_release: app.procesar_y_mostrar()
        
        Widget:
'''

class RegistroApp(MDApp):
    def build(self):
        self.preparar_db()
        return Builder.load_string(KV)

    def preparar_db(self):
        conn = sqlite3.connect("usuarios.db")
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS usuarios 
                          (id INTEGER PRIMARY KEY, nombre TEXT, edad INTEGER, categoria TEXT)''')
        conn.commit()
        conn.close()

    def procesar_y_mostrar(self):
        nombre = self.root.ids.nombre_input.text
        edad_str = self.root.ids.edad_input.text
        
        if nombre and edad_str:
            edad = int(edad_str)
            categoria = obtener_categoria(edad)
            
            if guardar_en_db(nombre, edad, categoria):
                print(f"\n[SISTEMA] Datos guardados: {nombre}")
                self.imprimir_tabla_en_cmd()
                self.root.ids.nombre_input.text = ""
                self.root.ids.edad_input.text = ""

    def imprimir_tabla_en_cmd(self):
        conn = sqlite3.connect("usuarios.db")
        cursor = conn.cursor()
        cursor.execute("SELECT id, nombre, edad, categoria FROM usuarios")
        datos = cursor.fetchall()
        conn.close()

        encabezados = ["ID", "Nombre", "Edad", "Categoría"]
        print("\n--- TABLA DE USUARIOS EN BASE DE DATOS ---")
        print(tabulate(datos, headers=encabezados, tablefmt="grid"))
        print("------------------------------------------\n")

if __name__ == '__main__':
    RegistroApp().run()
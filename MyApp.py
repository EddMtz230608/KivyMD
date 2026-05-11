from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton

def obtener_categoria(edad):
    if edad < 13:
        return "Niño/a"
    elif edad < 18:
        return "Adolescente"
    elif edad < 65:
        return "Adulto/a"
    else:
        return "Adulto/a Mayor"

def guardar_datos(nombre, edad):
    try:
        with open("usuarios.txt", "a", encoding="utf-8") as f:
            f.write(f"Nombre: {nombre}, Edad: {edad}\n")
        return True
    except Exception as e:
        print(f"Error al guardar: {e}")
        return False


KV = '''
ScreenManager:
    MenuScreen:
    ResultScreen:

<MenuScreen>:
    name: 'menu'
    MDBoxLayout:
        orientation: 'vertical'
        padding: "20dp"
        spacing: "20dp"

        MDTopAppBar:
            title: "Registro de Usuario"
            elevation: 4

        Widget:
            size_hint_y: None
            height: "20dp"

        MDTextField:
            id: nombre_input
            hint_text: "Ingresa tu nombre"
            helper_text: "Campo obligatorio"
            helper_text_mode: "on_error"
            icon_right: "account"

        MDTextField:
            id: edad_input
            hint_text: "Ingresa tu edad"
            helper_text: "Solo números válidos"
            helper_text_mode: "on_error"
            icon_right: "numeric"
            input_filter: "int"

        MDRaisedButton:
            text: "PROCESAR Y GUARDAR"
            pos_hint: {"center_x": .5}
            on_release: app.validar_y_continuar()

        Widget:

<ResultScreen>:
    name: 'resultado'
    MDBoxLayout:
        orientation: 'vertical'
        padding: "20dp"
        spacing: "20dp"

        MDLabel:
            id: mensaje_label
            text: ""
            halign: "center"
            theme_text_color: "Primary"
            font_style: "H5"

        MDRectangleFlatButton:
            text: "VOLVER"
            pos_hint: {"center_x": .5}
            on_release: app.root.current = 'menu'
'''

class MenuScreen(Screen):
    pass

class ResultScreen(Screen):
    pass

class RegistroApp(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.primary_palette = "Green"
        return Builder.load_string(KV)

    def mostrar_error(self, texto):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Error de validación",
                buttons=[MDFlatButton(text="OK", on_release=lambda x: self.dialog.dismiss())],
            )
        self.dialog.text = texto
        self.dialog.open()

    def validar_y_continuar(self):
        nombre = self.root.get_screen('menu').ids.nombre_input.text.strip()
        edad_str = self.root.get_screen('menu').ids.edad_input.text.strip()

        if not nombre or not edad_str:
            self.mostrar_error("Por favor, completa todos los campos.")
            return
        
        try:
            edad = int(edad_str)
            if edad < 0 or edad > 120:
                raise ValueError
        except ValueError:
            self.mostrar_error("Ingresa una edad válida (0-120).")
            return

        categoria = obtener_categoria(edad)
        exito = guardar_datos(nombre, edad)

        if exito:
            mensaje = f"¡Hola {nombre}!\nTu categoría es: {categoria}\n\nDatos guardados con éxito."
            self.root.get_screen('resultado').ids.mensaje_label.text = mensaje
            self.root.current = 'resultado'
        else:
            self.mostrar_error("No se pudo guardar la información.")

if __name__ == '__main__':
    RegistroApp().run()
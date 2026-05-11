from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.toolbar import MDTopAppBar
from kivymd.uix.label import MDLabel

class MyApp(MDApp):
    def build(self):


        screen = MDScreen()

        toolbar = MDTopAppBar(
            title="Mi aplicación",
            pos_hint={"top": 1},
            left_action_items=[["menu", lambda x: print("Menu")]],
            right_action_items=[["cog", lambda x: print("Config")]],
        )
        
        label = MDLabel(
            text="Bienvenido a mi aplicación",
            halign="center",
        )

        screen.add_widget(toolbar)
        screen.add_widget(label)

        return screen


if __name__ == "__main__":
    MyApp().run()
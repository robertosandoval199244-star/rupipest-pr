from __future__ import annotations

from kivy.app import App
from kivy.core.window import Window
from kivy.uix.screenmanager import ScreenManager, FadeTransition

from database import inicializar_db
from screens.clientes import ClientesScreen
from screens.inspecciones import InspeccionesScreen
from screens.login import LoginScreen
from screens.menu import MenuScreen
from screens.reportes import ReportesScreen
from widgets import COLOR_BG


class RupipestApp(App):
    title = "Rupipest Móvil"

    def build(self):
        Window.clearcolor = COLOR_BG
        inicializar_db()

        sm = ScreenManager(transition=FadeTransition(duration=0.18))
        sm.add_widget(LoginScreen(name="login"))
        sm.add_widget(MenuScreen(name="menu"))
        sm.add_widget(ClientesScreen(name="clientes"))
        sm.add_widget(InspeccionesScreen(name="inspecciones"))
        sm.add_widget(ReportesScreen(name="reportes"))
        return sm


if __name__ == "__main__":
    RupipestApp().run()

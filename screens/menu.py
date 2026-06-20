from __future__ import annotations

from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.screenmanager import Screen

from widgets import AccentButton, AppLabel, Card, MutedLabel, PrimaryButton, TitleLabel


class MenuScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._build()

    def _build(self):
        root = BoxLayout(orientation="vertical", padding=dp(14), spacing=dp(12))

        header = Card(orientation="vertical", size_hint_y=None, height=dp(130), padding=dp(16))
        header.add_widget(TitleLabel(text="Panel principal", font_size="24sp"))
        header.add_widget(AppLabel(text="Gestión móvil para servicio técnico de control de plagas."))
        header.add_widget(MutedLabel(text="Clientes · Inspecciones · Reportes · Certificados"))
        root.add_widget(header)

        grid = GridLayout(cols=1, spacing=dp(10), size_hint_y=None)
        grid.bind(minimum_height=grid.setter("height"))

        buttons = [
            ("Clientes", "clientes"),
            ("Inspecciones", "inspecciones"),
            ("Reportes", "reportes"),
        ]
        for text, screen in buttons:
            btn = PrimaryButton(text=text, size_hint_y=None, height=dp(58))
            btn.bind(on_release=lambda _btn, s=screen: setattr(self.manager, "current", s))
            grid.add_widget(btn)

        cert = AccentButton(text="Certificados / Expediente digital (siguiente etapa)", size_hint_y=None, height=dp(58))
        grid.add_widget(cert)
        root.add_widget(grid)

        logout = PrimaryButton(text="Cerrar sesión", size_hint_y=None, height=dp(48))
        logout.bind(on_release=lambda *_: setattr(self.manager, "current", "login"))
        root.add_widget(logout)
        self.add_widget(root)

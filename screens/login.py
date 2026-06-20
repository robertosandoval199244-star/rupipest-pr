from __future__ import annotations

from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.screenmanager import Screen

from database import validar_usuario
from widgets import AccentButton, AppLabel, Card, Input, MutedLabel, PrimaryButton, TitleLabel


class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.usuario = Input(hint_text="Usuario")
        self.password = Input(hint_text="Contraseña", password=True)
        self.msg = MutedLabel(text="Usuario inicial: admin | Contraseña: 1234", size_hint_y=None, height=dp(24))
        self._build()

    def _build(self):
        root = BoxLayout(orientation="vertical", padding=dp(22), spacing=dp(18))

        top = BoxLayout(orientation="vertical", size_hint_y=None, height=dp(170), spacing=dp(8))
        top.add_widget(Image(source="assets/logo.png", size_hint_y=None, height=dp(92)))
        top.add_widget(TitleLabel(text="Rupipest Móvil", halign="center", font_size="26sp"))
        top.add_widget(AppLabel(text="Control de plagas e inspecciones", halign="center", font_size="14sp"))
        root.add_widget(top)

        card = Card(orientation="vertical", size_hint_y=None, height=dp(270), spacing=dp(12), padding=dp(18))
        card.add_widget(TitleLabel(text="Iniciar sesión", font_size="20sp", size_hint_y=None, height=dp(34)))
        card.add_widget(self.usuario)
        card.add_widget(self.password)
        card.add_widget(self.msg)
        login_btn = PrimaryButton(text="Entrar")
        login_btn.bind(on_release=self.login)
        card.add_widget(login_btn)
        root.add_widget(card)

        footer = MutedLabel(
            text="Versión base APK · SQLite local · Lista para personalizar",
            halign="center",
            size_hint_y=None,
            height=dp(36),
        )
        root.add_widget(footer)
        self.add_widget(root)

    def login(self, *_args):
        user = validar_usuario(self.usuario.text, self.password.text)
        if not user:
            self.msg.text = "Usuario o contraseña incorrectos."
            return
        self.usuario.text = ""
        self.password.text = ""
        self.msg.text = "Usuario inicial: admin | Contraseña: 1234"
        self.manager.current = "menu"

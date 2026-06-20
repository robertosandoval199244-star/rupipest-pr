from __future__ import annotations

from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.screenmanager import Screen

from widgets import AppLabel, COLOR_PRIMARY, COLOR_PRIMARY_DARK, PrimaryButton, TitleLabel


class BaseScreen(Screen):
    def root_layout(self, title: str, subtitle: str = "") -> BoxLayout:
        root = BoxLayout(orientation="vertical", spacing=dp(12), padding=dp(14))

        header = BoxLayout(orientation="horizontal", size_hint_y=None, height=dp(74), spacing=dp(10))
        logo = Image(source="assets/logo.png", size_hint=(None, None), size=(dp(58), dp(58)))
        text_box = BoxLayout(orientation="vertical", spacing=dp(2))
        text_box.add_widget(TitleLabel(text=title, color=(1, 1, 1, 1)))
        if subtitle:
            text_box.add_widget(AppLabel(text=subtitle, color=(0.88, 0.94, 0.90, 1), font_size="13sp"))
        header.add_widget(logo)
        header.add_widget(text_box)
        root.add_widget(header)
        return root

    def go(self, screen_name: str) -> None:
        self.manager.current = screen_name

    def back_menu_button(self) -> PrimaryButton:
        btn = PrimaryButton(text="← Volver al menú", size_hint_y=None, height=dp(44))
        btn.background_color = COLOR_PRIMARY_DARK
        btn.bind(on_release=lambda *_: self.go("menu"))
        return btn

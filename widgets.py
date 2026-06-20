from __future__ import annotations

from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput


COLOR_PRIMARY = (0.03, 0.35, 0.23, 1)
COLOR_PRIMARY_DARK = (0.02, 0.22, 0.15, 1)
COLOR_ACCENT = (0.93, 0.75, 0.28, 1)
COLOR_BG = (0.94, 0.96, 0.94, 1)
COLOR_CARD = (1, 1, 1, 1)
COLOR_TEXT = (0.08, 0.13, 0.11, 1)
COLOR_MUTED = (0.35, 0.42, 0.39, 1)
COLOR_DANGER = (0.75, 0.18, 0.16, 1)


class Card(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.padding = kwargs.get("padding", dp(14))
        self.spacing = kwargs.get("spacing", dp(10))
        with self.canvas.before:
            Color(*COLOR_CARD)
            self._rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(16)])
        self.bind(pos=self._update_rect, size=self._update_rect)

    def _update_rect(self, *_args):
        self._rect.pos = self.pos
        self._rect.size = self.size


class PrimaryButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ""
        self.background_down = ""
        self.background_color = kwargs.get("background_color", COLOR_PRIMARY)
        self.color = (1, 1, 1, 1)
        self.bold = True
        self.font_size = kwargs.get("font_size", "16sp")
        self.size_hint_y = kwargs.get("size_hint_y", None)
        self.height = kwargs.get("height", dp(48))


class AccentButton(PrimaryButton):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_color = COLOR_ACCENT
        self.color = COLOR_TEXT


class DangerButton(PrimaryButton):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_color = COLOR_DANGER


class AppLabel(Label):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.color = kwargs.get("color", COLOR_TEXT)
        self.font_size = kwargs.get("font_size", "15sp")
        self.halign = kwargs.get("halign", "left")
        self.valign = kwargs.get("valign", "middle")
        self.text_size = kwargs.get("text_size", (self.width, None))
        self.bind(width=lambda *_: setattr(self, "text_size", (self.width, None)))


class TitleLabel(AppLabel):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bold = True
        self.font_size = kwargs.get("font_size", "22sp")


class MutedLabel(AppLabel):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.color = COLOR_MUTED
        self.font_size = kwargs.get("font_size", "13sp")


class Input(TextInput):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.multiline = kwargs.get("multiline", False)
        self.size_hint_y = kwargs.get("size_hint_y", None)
        self.height = kwargs.get("height", dp(46))
        self.padding = [dp(12), dp(12), dp(12), dp(12)]
        self.background_color = (1, 1, 1, 1)
        self.foreground_color = COLOR_TEXT
        self.cursor_color = COLOR_PRIMARY
        self.font_size = kwargs.get("font_size", "15sp")

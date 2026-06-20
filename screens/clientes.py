from __future__ import annotations

from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView

from database import crear_cliente, listar_clientes
from screens.base import BaseScreen
from widgets import AppLabel, Card, Input, MutedLabel, PrimaryButton, TitleLabel


class ClientesScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.nombre = Input(hint_text="Nombre del cliente")
        self.responsable = Input(hint_text="Responsable")
        self.telefono = Input(hint_text="Teléfono")
        self.direccion = Input(hint_text="Dirección")
        self.giro = Input(hint_text="Giro / actividad")
        self.msg = MutedLabel(text="", size_hint_y=None, height=dp(24))
        self.lista = BoxLayout(orientation="vertical", spacing=dp(8), size_hint_y=None)
        self.lista.bind(minimum_height=self.lista.setter("height"))
        self._build()

    def on_pre_enter(self, *_args):
        self.refrescar()

    def _build(self):
        root = self.root_layout("Clientes", "Alta rápida y consulta de clientes")

        form = Card(orientation="vertical", size_hint_y=None, height=dp(360), padding=dp(14), spacing=dp(8))
        form.add_widget(TitleLabel(text="Nuevo cliente", font_size="18sp", size_hint_y=None, height=dp(30)))
        form.add_widget(self.nombre)
        form.add_widget(self.responsable)
        form.add_widget(self.telefono)
        form.add_widget(self.direccion)
        form.add_widget(self.giro)
        form.add_widget(self.msg)
        save = PrimaryButton(text="Guardar cliente")
        save.bind(on_release=self.guardar)
        form.add_widget(save)
        root.add_widget(form)

        root.add_widget(TitleLabel(text="Clientes registrados", font_size="18sp", size_hint_y=None, height=dp(30)))
        scroll = ScrollView()
        scroll.add_widget(self.lista)
        root.add_widget(scroll)
        root.add_widget(self.back_menu_button())
        self.add_widget(root)

    def guardar(self, *_args):
        try:
            crear_cliente(
                self.nombre.text,
                self.responsable.text,
                self.telefono.text,
                self.direccion.text,
                self.giro.text,
            )
        except Exception as exc:
            self.msg.text = str(exc)
            return
        for campo in (self.nombre, self.responsable, self.telefono, self.direccion, self.giro):
            campo.text = ""
        self.msg.text = "Cliente guardado correctamente."
        self.refrescar()

    def refrescar(self):
        self.lista.clear_widgets()
        clientes = listar_clientes()
        if not clientes:
            self.lista.add_widget(MutedLabel(text="Aún no hay clientes registrados.", size_hint_y=None, height=dp(40)))
            return
        for c in clientes:
            card = Card(orientation="vertical", size_hint_y=None, height=dp(96), padding=dp(12), spacing=dp(2))
            card.add_widget(AppLabel(text=f"[b]{c['nombre']}[/b]", markup=True, size_hint_y=None, height=dp(24)))
            card.add_widget(MutedLabel(text=f"Responsable: {c.get('responsable') or '-'}", size_hint_y=None, height=dp(22)))
            card.add_widget(MutedLabel(text=f"Teléfono: {c.get('telefono') or '-'}", size_hint_y=None, height=dp(22)))
            self.lista.add_widget(card)

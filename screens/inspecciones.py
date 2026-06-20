from __future__ import annotations

from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.spinner import Spinner

from database import crear_inspeccion, listar_clientes, listar_inspecciones
from screens.base import BaseScreen
from widgets import AppLabel, Card, Input, MutedLabel, PrimaryButton, TitleLabel


class InspeccionesScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.clientes = []
        self.cliente_spinner = Spinner(text="Seleccione cliente", values=[], size_hint_y=None, height=dp(48))
        self.tipo = Input(hint_text="Tipo de servicio: inspección, monitoreo, aplicación...")
        self.plaga = Input(hint_text="Plaga detectada")
        self.observaciones = Input(hint_text="Observaciones", multiline=True, height=dp(92))
        self.msg = MutedLabel(text="", size_hint_y=None, height=dp(24))
        self.lista = BoxLayout(orientation="vertical", spacing=dp(8), size_hint_y=None)
        self.lista.bind(minimum_height=self.lista.setter("height"))
        self._build()

    def on_pre_enter(self, *_args):
        self.cargar_clientes()
        self.refrescar()

    def _build(self):
        root = self.root_layout("Inspecciones", "Registro técnico en sitio")

        form = Card(orientation="vertical", size_hint_y=None, height=dp(390), padding=dp(14), spacing=dp(8))
        form.add_widget(TitleLabel(text="Nueva inspección", font_size="18sp", size_hint_y=None, height=dp(30)))
        form.add_widget(self.cliente_spinner)
        form.add_widget(self.tipo)
        form.add_widget(self.plaga)
        form.add_widget(self.observaciones)
        form.add_widget(self.msg)
        save = PrimaryButton(text="Guardar inspección")
        save.bind(on_release=self.guardar)
        form.add_widget(save)
        root.add_widget(form)

        root.add_widget(TitleLabel(text="Últimas inspecciones", font_size="18sp", size_hint_y=None, height=dp(30)))
        scroll = ScrollView()
        scroll.add_widget(self.lista)
        root.add_widget(scroll)
        root.add_widget(self.back_menu_button())
        self.add_widget(root)

    def cargar_clientes(self):
        self.clientes = listar_clientes()
        values = [f"{c['id']} - {c['nombre']}" for c in self.clientes]
        self.cliente_spinner.values = values
        if values and self.cliente_spinner.text == "Seleccione cliente":
            self.cliente_spinner.text = values[0]
        elif not values:
            self.cliente_spinner.text = "No hay clientes"

    def _cliente_id(self) -> int:
        text = self.cliente_spinner.text or ""
        if " - " not in text:
            return 0
        return int(text.split(" - ", 1)[0])

    def guardar(self, *_args):
        try:
            crear_inspeccion(
                self._cliente_id(),
                self.tipo.text,
                self.plaga.text,
                self.observaciones.text,
            )
        except Exception as exc:
            self.msg.text = str(exc)
            return
        for campo in (self.tipo, self.plaga, self.observaciones):
            campo.text = ""
        self.msg.text = "Inspección guardada correctamente."
        self.refrescar()

    def refrescar(self):
        self.lista.clear_widgets()
        inspecciones = listar_inspecciones()
        if not inspecciones:
            self.lista.add_widget(MutedLabel(text="Aún no hay inspecciones registradas.", size_hint_y=None, height=dp(40)))
            return
        for i in inspecciones[:20]:
            card = Card(orientation="vertical", size_hint_y=None, height=dp(120), padding=dp(12), spacing=dp(2))
            card.add_widget(AppLabel(text=f"[b]{i['cliente_nombre']}[/b] · {i['fecha']}", markup=True, size_hint_y=None, height=dp(24)))
            card.add_widget(MutedLabel(text=f"Servicio: {i.get('tipo_servicio') or '-'}", size_hint_y=None, height=dp(22)))
            card.add_widget(MutedLabel(text=f"Plaga: {i.get('plaga_detectada') or '-'}", size_hint_y=None, height=dp(22)))
            card.add_widget(MutedLabel(text=f"Estado: {i.get('estado') or '-'}", size_hint_y=None, height=dp(22)))
            self.lista.add_widget(card)

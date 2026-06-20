from __future__ import annotations

from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView

from database import listar_clientes, listar_inspecciones
from screens.base import BaseScreen
from widgets import AppLabel, Card, MutedLabel, TitleLabel


class ReportesScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.contenido = BoxLayout(orientation="vertical", spacing=dp(8), size_hint_y=None)
        self.contenido.bind(minimum_height=self.contenido.setter("height"))
        self._build()

    def on_pre_enter(self, *_args):
        self.refrescar()

    def _build(self):
        root = self.root_layout("Reportes", "Resumen operativo local")
        scroll = ScrollView()
        scroll.add_widget(self.contenido)
        root.add_widget(scroll)
        root.add_widget(self.back_menu_button())
        self.add_widget(root)

    def refrescar(self):
        self.contenido.clear_widgets()
        clientes = listar_clientes()
        inspecciones = listar_inspecciones()

        resumen = Card(orientation="vertical", size_hint_y=None, height=dp(135), padding=dp(14), spacing=dp(4))
        resumen.add_widget(TitleLabel(text="Resumen", font_size="20sp", size_hint_y=None, height=dp(30)))
        resumen.add_widget(AppLabel(text=f"Clientes activos: {len(clientes)}", size_hint_y=None, height=dp(26)))
        resumen.add_widget(AppLabel(text=f"Inspecciones registradas: {len(inspecciones)}", size_hint_y=None, height=dp(26)))
        resumen.add_widget(MutedLabel(text="La exportación PDF se agregará en la siguiente etapa.", size_hint_y=None, height=dp(26)))
        self.contenido.add_widget(resumen)

        if not inspecciones:
            self.contenido.add_widget(MutedLabel(text="Sin datos para mostrar.", size_hint_y=None, height=dp(40)))
            return

        self.contenido.add_widget(TitleLabel(text="Últimos registros", font_size="18sp", size_hint_y=None, height=dp(36)))
        for i in inspecciones[:15]:
            card = Card(orientation="vertical", size_hint_y=None, height=dp(108), padding=dp(12), spacing=dp(2))
            card.add_widget(AppLabel(text=f"[b]{i['cliente_nombre']}[/b]", markup=True, size_hint_y=None, height=dp(24)))
            card.add_widget(MutedLabel(text=f"Fecha: {i['fecha']}", size_hint_y=None, height=dp(22)))
            card.add_widget(MutedLabel(text=f"Servicio: {i.get('tipo_servicio') or '-'}", size_hint_y=None, height=dp(22)))
            card.add_widget(MutedLabel(text=f"Observaciones: {(i.get('observaciones') or '-')[:55]}", size_hint_y=None, height=dp(22)))
            self.contenido.add_widget(card)

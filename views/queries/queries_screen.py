from kivy.uix.screenmanager import Screen
from kivy.lang import Builder
from kivy.properties import StringProperty

from services.supabase_service import (
    reports_by_status,
    top_zones,
    recent_reports
)

Builder.load_file(
    "views/queries/queries_screen.kv"
)


class QueriesScreen(Screen):

    estados_text = StringProperty("")
    zonas_text = StringProperty("")
    recientes_text = StringProperty("")

    def on_pre_enter(self):

        self.load_data()

    def load_data(self):

        # =====================
        # ESTADOS
        # =====================

        estados = reports_by_status()

        estado_lines = []

        for estado, total in estados.items():

            estado_lines.append(
                f"{estado}: {total}"
            )

        self.estados_text = "\n".join(
            estado_lines
        )

        # =====================
        # ZONAS
        # =====================

        zonas = top_zones()

        zonas_ordenadas = sorted(

            zonas.items(),

            key=lambda x: x[1],

            reverse=True
        )

        zona_lines = []

        for zona, total in zonas_ordenadas:

            zona_lines.append(
                f"{zona}: {total}"
            )

        self.zonas_text = "\n".join(
            zona_lines
        )

        # =====================
        # RECIENTES
        # =====================

        recientes = recent_reports(4)

        recientes_lines = []

        for reporte in recientes:

            recientes_lines.append(

                f"{reporte['estado_servicio']}"

                f"\n{reporte['fecha_reporte']}"

            )

        self.recientes_text = "\n\n".join(
            recientes_lines
        )
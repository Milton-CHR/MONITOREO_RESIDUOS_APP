from kivy.uix.screenmanager import Screen
from kivy.lang import Builder
from kivy.properties import StringProperty

from services.supabase_service import (
    chart_data
)

Builder.load_file(
    "views/charts/charts_screen.kv"
)


class ChartsScreen(Screen):

    acumulacion_text = StringProperty("")
    no_recolectado_text = StringProperty("")
    retrasado_text = StringProperty("")

    def make_bar(self, value, max_value):

        if max_value == 0:
            return ""

        length = int(
            (value / max_value) * 20
        )

        return "؝" * length

    def on_pre_enter(self):

        data = chart_data()

        acumulacion = data["acumulacion"]

        no_recolectado = data["no_recolectado"]

        retrasado = data["retrasado"]

        max_value = max(

            acumulacion,

            no_recolectado,

            retrasado,

            1
        )

        self.acumulacion_text = (

            self.make_bar(
                acumulacion,
                max_value
            )

            +

            f"  {acumulacion}"
        )

        self.no_recolectado_text = (

            self.make_bar(
                no_recolectado,
                max_value
            )

            +

            f"  {no_recolectado}"
        )

        self.retrasado_text = (

            self.make_bar(
                retrasado,
                max_value
            )

            +

            f"  {retrasado}"
        )
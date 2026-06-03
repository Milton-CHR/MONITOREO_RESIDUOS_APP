from kivy.uix.screenmanager import Screen
from kivy.lang import Builder
from kivy.properties import StringProperty

from kivy.clock import Clock

from kivy.uix.popup import Popup
from kivy.uix.label import Label

from utils.tips import get_random_tip
from utils.time_service import get_current_datetime
from utils.location_service import LocationService

from controllers.report_controller import ReportController

from services.supabase_service import (
    insert_location,
    insert_report
)
try: 
    from android.permissions import (
        request_permissions, 
        Permission
    )
except:
    request_permissions = None

Builder.load_file("views/home/home_screen.kv")


class HomeScreen(Screen):

    random_tip = StringProperty("")
    current_date = StringProperty("")
    current_address = StringProperty(
        "Obteniendo direccion..."
    )

    def __init__(self, **kwargs):

        super().__init__(**kwargs)

        self.random_tip = get_random_tip()

        dt = get_current_datetime()

        self.current_date = (
            f"{dt['fecha']}  {dt['hora']}"
        )

        if request_permissions:    
            request_permissions([
                Permission.ACCESS_FINE_LOCATION,
                Permission.ACCESS_COARSE_LOCATION
            ])

        LocationService.start_gps() 

        Clock.schedule_once(
            self.update_address,
            55
        )

    def show_popup(self, message):

        popup = Popup(

            title="EcoReporta",

            content=Label(
                text=message
            ),

            size_hint=(0.7, 0.3)
        )

        popup.open()

    def update_address(self, dt):

        self.current_address = (
            LocationService.get_address()
        )

    def select_status(self, button_name, status):

        buttons = [
            self.ids.btn_retrasado,
            self.ids.btn_no_recolectado,
            self.ids.btn_acumulacion
        ]

        for btn in buttons:
            btn.is_selected = False

        self.ids[button_name].is_selected = True

        ReportController.set_status(status)

    def clear_form(self):

        buttons = [
            self.ids.btn_retrasado,
            self.ids.btn_no_recolectado,
            self.ids.btn_acumulacion
        ]

        for btn in buttons:
            btn.is_selected = False

        self.ids.observacion_input.text = ""
        self.ids.detalle_input.text = ""

        ReportController.clear_status()

    def save_report(self):

        zona = (
            self.ids.zone_spinner.text
        )

        if zona == "Seleccionar zona":

            self.show_popup(
                "Seleccione una zona"
            )

            return

        estado = (
            ReportController.selected_status
        )

        if estado is None:

            self.show_popup(
                "Seleccione un estado"
            )

            return

        zone_map = {

            "Plan 3000": 1,

            "Villa Primero de Mayo": 2,

            "Pampa de la Isla": 3
        }

        id_zona = zone_map[zona]

        self.update_address(None)

        lat, lon = (
            LocationService.get_coordinates()
        )

        direccion = (
            self.current_address
        )

        detalle = (
            self.ids.detalle_input.text
        )

        if detalle.strip():

            direccion = (
                f"{direccion} | {detalle}"
            )

        ubicacion_data = {

            "direccion": direccion,

            "latitud": lat,

            "longitud": lon,

            "id_zona": id_zona
        }

        id_ubicacion = (
            insert_location(ubicacion_data)
        )

        if id_ubicacion is None:

            self.show_popup(
                "Error guardando ubicacion"
            )

            return

        dt = get_current_datetime()

        reporte_data = {


            "estado_servicio": estado,

            "descripcion":
                self.ids.observacion_input.text,

            "id_ubicacion": id_ubicacion
        }

        status = insert_report(
            reporte_data
        )

        if status in [200, 201]:

            self.show_popup(
                "Reporte guardado exitosamente"
            )

            self.clear_form()

        else:

            self.show_popup(
                "Error guardando reporte"
            )
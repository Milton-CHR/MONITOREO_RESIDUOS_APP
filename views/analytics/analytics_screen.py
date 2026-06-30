from kivy.uix.screenmanager import Screen
from kivy.lang import Builder
from kivy.properties import StringProperty

from services.supabase_service import (
    total_reports,
    most_common_status,
    most_critical_zone,
    reports_today
)

Builder.load_file(
    "views/analytics/analytics_screen.kv"
)


class AnalyticsScreen(Screen):

    total_text = StringProperty("")
    status_text = StringProperty("")
    zone_text = StringProperty("")
    today_text = StringProperty("")

    def on_pre_enter(self):

        self.load_data()

    def load_data(self):

        self.total_text = str(
            total_reports()
        )

        self.status_text = (
            most_common_status()
        )

        self.zone_text = (
            most_critical_zone()
        )

        self.today_text = str(
            reports_today()
        )
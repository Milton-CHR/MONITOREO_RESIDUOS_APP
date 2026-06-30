from kivy.app import App
from kivy.uix.screenmanager import ScreenManager

from views.home.home_screen import HomeScreen
from views.queries.queries_screen import QueriesScreen
from views.analytics.analytics_screen import AnalyticsScreen
from views.charts.charts_screen import ChartsScreen


class EcoReportaApp(App):

    def build(self):

        self.title = "EcoReporta"

        sm = ScreenManager()

        sm.add_widget(
            HomeScreen(name="home")
        )

        sm.add_widget(
            QueriesScreen(name="queries")
        )

        sm.add_widget(
            AnalyticsScreen(name="analytics")
        )

        sm.add_widget(
            ChartsScreen(name="charts")
        )

        return sm


if __name__ == "__main__":
    EcoReportaApp().run()
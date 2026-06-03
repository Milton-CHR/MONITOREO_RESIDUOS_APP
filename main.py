from kivy.app import App
from views.home.home_screen import HomeScreen


class EcoReportaApp(App):
    def build(self):
        self.title = "EcoReporta"
        return HomeScreen()


if __name__ == "__main__":
    EcoReportaApp().run()
from kivy.uix.button import Button
from kivy.properties import (
    ListProperty,
    BooleanProperty
)

from kivy.lang import Builder


Builder.load_file(
    "widgets/rounded_button/rounded_button.kv"
)


class RoundedButton(Button):

    bg_color = ListProperty(
        [0.2, 0.6, 0.3, 1]
    )

    active_color = ListProperty(
        [0.1, 0.35, 0.8, 1]
    )

    is_selected = BooleanProperty(False)
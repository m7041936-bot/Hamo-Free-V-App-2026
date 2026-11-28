from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.06, 0.06, 0.07, 1)

class HamoApp(App):
    def build(self):
        root = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        root.add_widget(Label(
            text="[b]HAMO FREE «V»[/b]",
            markup=True,
            font_size=28,
            color=(1, 0.1, 0.15, 1),
            size_hint_y=0.2
        ))

        root.add_widget(Label(
            text="REWARDS • SECURITY • BALANCE",
            font_size=12
        ))

        items = [
            "Vodafone Offers",
            "Internet Packages",
            "Security Alerts",
            "My Balance"
        ]

        for item in items:
            btn = Button(
                text=item,
                background_normal="",
                background_color=(0.75, 0.02, 0.08, 1),
                size_hint_y=None,
                height=60
            )
            root.add_widget(btn)

        root.add_widget(Label(
            text="BY MOHAMED ELSAIYED"
        ))

        return root

HamoApp().run()

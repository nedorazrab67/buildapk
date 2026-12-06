from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.properties import StringProperty

KV = '''
MDScreen:
    md_bg_color: self.theme_cls.backgroundColor

    MDBoxLayout:
        orientation: "vertical"
        spacing: "8dp"
        padding: "8dp"

        MDLabel:
            id: display
            text: app.expression or "0"
            halign: "right"
            valign: "center"
            font_style: "H3"
            size_hint_y: 0.2

        MDGridLayout:
            cols: 4
            spacing: "4dp"
            size_hint_y: 0.8

            # Ряд 1
            MDRaisedButton:
                text: "C"
                on_release: app.clear()
            MDRaisedButton:
                text: "←"
                on_release: app.backspace()
            MDRaisedButton:
                text: "%"
                on_release: app.add("%")
            MDRaisedButton:
                text: "/"
                on_release: app.add("/")

            # Ряд 2
            MDRaisedButton:
                text: "7"
                on_release: app.add("7")
            MDRaisedButton:
                text: "8"
                on_release: app.add("8")
            MDRaisedButton:
                text: "9"
                on_release: app.add("9")
            MDRaisedButton:
                text: "*"
                on_release: app.add("*")

            # Ряд 3
            MDRaisedButton:
                text: "4"
                on_release: app.add("4")
            MDRaisedButton:
                text: "5"
                on_release: app.add("5")
            MDRaisedButton:
                text: "6"
                on_release: app.add("6")
            MDRaisedButton:
                text: "-"
                on_release: app.add("-")

            # Ряд 4
            MDRaisedButton:
                text: "1"
                on_release: app.add("1")
            MDRaisedButton:
                text: "2"
                on_release: app.add("2")
            MDRaisedButton:
                text: "3"
                on_release: app.add("3")
            MDRaisedButton:
                text: "+"
                on_release: app.add("+")

            # Ряд 5
            MDRaisedButton:
                text: "0"
                on_release: app.add("0")
            MDRaisedButton:
                text: "."
                on_release: app.add(".")
            MDRaisedButton:
                text: "="
                on_release: app.calculate()
            MDRaisedButton:
                text: "="
                on_release: app.calculate()
'''

class CalculatorApp(MDApp):
    expression = StringProperty("")

    def build(self):
        self.theme_cls.primary_palette = "Blue"
        return Builder.load_string(KV)

    def add(self, char):
        self.expression += char

    def clear(self):
        self.expression = ""

    def backspace(self):
        self.expression = self.expression[:-1]

    def calculate(self):
        try:
            # Безопасное вычисление (только цифры и операторы)
            allowed = set("0123456789.+-*/%() ")
            if not all(c in allowed for c in self.expression):
                raise ValueError
            result = str(eval(self.expression))
            self.expression = result
        except Exception:
            self.expression = "Error"

if __name__ == "__main__":
    CalculatorApp().run()
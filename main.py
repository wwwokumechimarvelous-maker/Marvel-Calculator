
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
import ast
import operator

Window.clearcolor = (0.04, 0.07, 0.13, 1)

OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

def calculate(node):
    if isinstance(node, ast.Expression):
        return calculate(node.body)
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPS:
        return OPS[type(node.op)](
            calculate(node.left), calculate(node.right)
        )
    if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
        return OPS[type(node.op)](calculate(node.operand))
    raise ValueError("Invalid expression")


class MarvelCalculator(App):

    def build(self):
        self.expression = ""

        root = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=12
        )

        title = Label(
            text="[b]MARVEL CALCULATOR[/b]",
            markup=True,
            font_size="25sp",
            color=(0.85, 0.68, 0.32, 1),
            size_hint_y=0.12
        )
        root.add_widget(title)

        self.display = TextInput(
            text="0",
            readonly=True,
            halign="right",
            font_size="38sp",
            background_color=(0.08, 0.12, 0.20, 1),
            foreground_color=(1, 1, 1, 1),
            cursor_color=(0.85, 0.68, 0.32, 1),
            size_hint_y=0.23
        )
        root.add_widget(self.display)

        buttons = [
            "C", "⌫", "÷", "×",
            "7", "8", "9", "−",
            "4", "5", "6", "+",
            "1", "2", "3", "=",
            "0", ".", "00", "%"
        ]

        grid = GridLayout(cols=4, spacing=8)

        for item in buttons:
            btn = Button(
                text=item,
                font_size="23sp",
                bold=True,
                background_normal="",
                background_color=(
                    (0.82, 0.63, 0.28, 1)
                    if item in ["=", "+", "−", "×", "÷"]
                    else (0.12, 0.18, 0.28, 1)
                ),
                color=(1, 1, 1, 1)
            )
            btn.bind(on_press=self.press)
            grid.add_widget(btn)

        root.add_widget(grid)
        return root

    def press(self, button):
        value = button.text

        if value == "C":
            self.expression = ""

        elif value == "⌫":
            self.expression = self.expression[:-1]

        elif value == "=":
            try:
                expr = self.expression.replace("÷", "/")
                expr = expr.replace("×", "*")
                expr = expr.replace("−", "-")
                tree = ast.parse(expr, mode="eval")
                result = calculate(tree)

                if isinstance(result, float) and not result.is_integer():
                    self.expression = str(round(result, 10))
                else:
                    self.expression = str(int(result))

            except ZeroDivisionError:
                self.expression = "Cannot divide by zero"
            except Exception:
                self.expression = "Error"

        elif value == "%":
            try:
                result = calculate(
                    ast.parse(self.expression, mode="eval")
                )
                self.expression = str(result / 100)
            except Exception:
                self.expression = ""

        else:
            if self.expression in ("Error", "Cannot divide by zero"):
                self.expression = ""
            self.expression += value

        self.display.text = self.expression or "0"


if __name__ == "__main__":
    MarvelCalculator().run()

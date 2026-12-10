import tkinter as tk


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("320x430")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.expression = ""
        self.just_evaluated = False

        self.display_var = tk.StringVar(value="0")

        self._build_ui()
        self._bind_keys()

    def _build_ui(self):
        display_frame = tk.Frame(self.root, bg="#1e1e2e", padx=12, pady=16)
        display_frame.pack(fill="x")

        display_entry = tk.Entry(
            display_frame,
            textvariable=self.display_var,
            font=("Segoe UI", 26, "bold"),
            bg="#2a2a3c",
            fg="#ffffff",
            bd=0,
            justify="right",
            state="readonly",
            readonlybackground="#2a2a3c",
        )
        display_entry.pack(fill="x", ipady=14, padx=4)

        buttons_frame = tk.Frame(self.root, bg="#1e1e2e", padx=10, pady=4)
        buttons_frame.pack(expand=True, fill="both")

        button_layout = [
            [("C", "#f38ba8"), ("⌫", "#45475a"), ("%", "#45475a"), ("/", "#89b4fa")],
            [("7", "#313244"), ("8", "#313244"), ("9", "#313244"), ("*", "#89b4fa")],
            [("4", "#313244"), ("5", "#313244"), ("6", "#313244"), ("-", "#89b4fa")],
            [("1", "#313244"), ("2", "#313244"), ("3", "#313244"), ("+", "#89b4fa")],
            [("00", "#313244"), ("0", "#313244"), (".", "#313244"), ("=", "#a6e3a1")],
        ]

        for row_idx, row in enumerate(button_layout):
            buttons_frame.rowconfigure(row_idx, weight=1)
            for col_idx, (label, bg_color) in enumerate(row):
                buttons_frame.columnconfigure(col_idx, weight=1)
                fg_color = "#11111b" if bg_color in ("#89b4fa", "#a6e3a1") else "#ffffff"

                btn = tk.Button(
                    buttons_frame,
                    text=label,
                    font=("Segoe UI", 16, "bold"),
                    bg=bg_color,
                    fg=fg_color,
                    activebackground="#585b70",
                    activeforeground="#ffffff",
                    bd=0,
                    relief="flat",
                    cursor="hand2",
                    command=lambda val=label: self._on_button_click(val),
                )
                btn.grid(row=row_idx, column=col_idx, sticky="nsew", padx=4, pady=4)

    def _bind_keys(self):
        self.root.bind("<Return>", lambda event: self._on_button_click("="))
        self.root.bind("<BackSpace>", lambda event: self._on_button_click("⌫"))
        self.root.bind("<Escape>", lambda event: self._on_button_click("C"))

        for ch in "0123456789+-*/.%":
            self.root.bind(ch, lambda event, c=ch: self._on_button_click(c))

    def _on_button_click(self, value):
        if value == "C":
            self.expression = ""
            self.just_evaluated = False
            self.display_var.set("0")
            return

        if value == "⌫":
            if self.just_evaluated or self.display_var.get() in ("Error", "Div by 0"):
                self.expression = ""
                self.just_evaluated = False
                self.display_var.set("0")
                return
            self.expression = self.expression[:-1]
            self.display_var.set(self.expression if self.expression else "0")
            return

        if value == "=":
            self._evaluate_expression()
            return

        if value in "+-*/%":
            if not self.expression:
                if value == "-":
                    self.expression = "-"
                    self.just_evaluated = False
                    self.display_var.set(self.expression)
                return

            if self.expression[-1] in "+-*/%.":
                self.expression = self.expression[:-1] + value
            else:
                self.expression += value
            self.just_evaluated = False
            self.display_var.set(self.expression)
            return

        # Numbers and decimal point
        if self.just_evaluated:
            self.expression = "" if value != "." else "0"
            self.just_evaluated = False

        if value == ".":
            current_token = self._current_number_token()
            if "." in current_token:
                return
            if not current_token:
                self.expression += "0."
                self.display_var.set(self.expression)
                return

        self.expression += value
        self.display_var.set(self.expression)

    def _current_number_token(self):
        for i in range(len(self.expression) - 1, -1, -1):
            if self.expression[i] in "+-*/%":
                return self.expression[i + 1 :]
        return self.expression

    def _evaluate_expression(self):
        if not self.expression:
            return

        expr = self.expression
        while expr and expr[-1] in "+-*/%.":
            expr = expr[:-1]

        if not expr:
            self.display_var.set("0")
            self.expression = ""
            return

        # Replace '%' with '/100' for percentage calculations
        safe_expr = expr.replace("%", "/100")

        try:
            # Restrict evaluation strictly to safe math characters
            allowed_chars = set("0123456789+-*/.() ")
            if not set(safe_expr).issubset(allowed_chars):
                raise ValueError("Invalid characters")

            result = eval(safe_expr, {"__builtins__": None}, {})
            if isinstance(result, float):
                result = round(result, 10)
                if result.is_integer():
                    result = int(result)

            self.display_var.set(str(result))
            self.expression = str(result)
            self.just_evaluated = True
        except ZeroDivisionError:
            self.display_var.set("Div by 0")
            self.expression = ""
            self.just_evaluated = True
        except Exception:
            self.display_var.set("Error")
            self.expression = ""
            self.just_evaluated = True


def main():
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
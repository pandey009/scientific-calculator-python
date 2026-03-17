import customtkinter as ctk
import math
import ast

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ScientificCalculator(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Scientific Calculator")
        self.geometry("400x650")
        self.resizable(False, False)
        
        # Display Screen
        self.display_var = ctk.StringVar(value="0")
        self.display = ctk.CTkEntry(
            self, 
            textvariable=self.display_var, 
            font=ctk.CTkFont(family="Arial", size=48, weight="bold"),
            justify="right", 
            state="readonly",
            height=80,
            border_width=0,
            fg_color="transparent",
            text_color="white"
        )
        self.display.pack(padx=20, pady=(40, 20), fill="x")

        # Buttons Grid Frame
        self.buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.buttons_frame.pack(padx=20, pady=10, fill="both", expand=True)

        for i in range(7):
            self.buttons_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            self.buttons_frame.grid_columnconfigure(i, weight=1)

        self.create_buttons()

        self.expression = ""
        self.new_input = True

    def create_buttons(self):
        button_layout = [
            ('sin', 'cos', 'tan', 'C'),
            ('asin', 'acos', 'atan', '⌫'),
            ('ln', 'log', '√', '/'),
            ('7', '8', '9', '*'),
            ('4', '5', '6', '-'),
            ('1', '2', '3', '+'),
            ('e', '0', '.', '=')
        ]

        # Colors
        num_color = "#2b2b2b"
        op_color = "#ff9f0a"
        func_color = "#3a3a3c"
        clear_color = "#ff3b30"
        text_color = "white"

        for row_idx, row in enumerate(button_layout):
            for col_idx, text in enumerate(row):
                
                # Determine button style
                if text in ['C']:
                    fg_color = clear_color
                    hover_color = "#ff6b6b"
                elif text in ['/', '*', '-', '+', '=']:
                    fg_color = op_color
                    hover_color = "#ffb84d"
                elif text in ['sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'ln', 'log', '√', '⌫']:
                    fg_color = func_color
                    hover_color = "#5c5c5e"
                else: # Numbers and dots
                    fg_color = num_color
                    hover_color = "#404040"

                btn = ctk.CTkButton(
                    self.buttons_frame, 
                    text=text,
                    font=ctk.CTkFont(size=20, weight="bold"),
                    fg_color=fg_color,
                    hover_color=hover_color,
                    text_color=text_color,
                    corner_radius=25,
                    command=lambda t=text: self.on_button_click(t)
                )
                btn.grid(row=row_idx, column=col_idx, sticky="nsew", padx=5, pady=5)

    def on_button_click(self, char):
        if char == 'C':
            self.expression = ""
            self.display_var.set("0")
            self.new_input = True
            return

        if char == '⌫':
            if not self.new_input:
                self.expression = self.expression[:-1]
                self.display_var.set(self.expression if self.expression else "0")
            if not self.expression:
                self.new_input = True
            return

        if char == '=':
            self.calculate()
            return

        if self.new_input:
            if char in ['/', '*', '-', '+']:
                self.expression = self.display_var.get() + char
            elif char in ['sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'ln', 'log', '√']:
                if self.display_var.get() == "0":
                    self.expression = char + '('
                else:
                    self.expression = char + '(' + self.display_var.get() + ')'
            else:
                self.expression = char
            self.new_input = False
        else:
            if char in ['sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'ln', 'log', '√']:
                self.expression += char + '('
            else:
                self.expression += char

        self.display_var.set(self.expression)

    def calculate(self):
        try:
            # Prepare expression for evaluation
            # Map math functions to safe environment
            safe_env = {
                'sin': lambda x: math.sin(math.radians(x)),
                'cos': lambda x: math.cos(math.radians(x)),
                'tan': lambda x: math.tan(math.radians(x)),
                'asin': lambda x: math.degrees(math.asin(x)),
                'acos': lambda x: math.degrees(math.acos(x)),
                'atan': lambda x: math.degrees(math.atan(x)),
                'ln': math.log,
                'log': math.log10,
                'sqrt': math.sqrt,
                '√': math.sqrt,
                'e': math.e,
                'pi': math.pi
            }

            # Replace explicit math symbols to match python functions/syntax if needed
            eval_expr = self.expression.replace('√', 'sqrt')

            # Ensure implicit multiplication is handled basicly (e.g., 2sin(30) -> 2*sin(30) is complex to parse via ast blindly)
            # We will rely on explicit symbols for now, assuming standard input formatting or evaluate via standard Python syntax parsing with custom globals.
            
            # Simple wrapper to parse safely, but since it's a closed set of UI inputs, eval with limited namespace is reasonably ok
            result = eval(eval_expr, {"__builtins__": None}, safe_env)
            
            # Formatting the output
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            elif isinstance(result, float):
                # Round to 8 decimal places to avoid floating point errors
                result = round(result, 8)
            
            self.display_var.set(str(result))
            self.expression = str(result)
            self.new_input = True

        except ZeroDivisionError:
            self.display_var.set("Error: Div by 0")
            self.expression = ""
            self.new_input = True
        except Exception as e:
            self.display_var.set("Error")
            self.expression = ""
            self.new_input = True


if __name__ == "__main__":
    app = ScientificCalculator()
    app.mainloop()

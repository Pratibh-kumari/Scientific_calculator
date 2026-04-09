import tkinter as tk
from logic.operations import CalculatorOperations
from utils.history import CalculationHistory


class CalculatorUI:
    def __init__(self, root):
        self.root = root
        self.operations = CalculatorOperations()
        self.history = CalculationHistory()
        self.expression = ""
        self.last_result = ""

        # Create display
        self.entry = tk.Entry(
            root,
            font=("Arial", 24),
            bg="#2d2d2d",
            fg="white",
            bd=0,
            justify="right"
        )
        self.entry.pack(fill="both", ipadx=8, ipady=25, padx=10, pady=10)

        # Create button frame
        self.button_frame = tk.Frame(root, bg="#1e1e1e")
        self.button_frame.pack(expand=True, fill="both")

        # Create buttons
        self.create_buttons()

        # Load history on startup
        self.history.load_from_file("calculation_history.json")

    def create_buttons(self):
        # Basic buttons
        basic_buttons = [
            ["7", "8", "9", "/", "C"],
            ["4", "5", "6", "*", "("],
            ["1", "2", "3", "-", ")"],
            ["0", ".", "=", "+"]
        ]

        # Scientific buttons
        scientific_buttons = [
            ["sin(", "cos(", "tan(", "log("],
            ["ln(", "sqrt(", "x²", "xʸ"],
            ["π", "e", "DEL", "ANS"]
        ]

        # Create basic buttons
        for row in range(4):
            for col in range(5):
                if row < len(basic_buttons) and col < len(basic_buttons[row]):
                    button_text = basic_buttons[row][col]
                else:
                    continue

                button = tk.Button(
                    self.button_frame,
                    text=button_text,
                    font=("Arial", 14),
                    bg="#333",
                    fg="white",
                    bd=0,
                    command=lambda value=button_text: self.on_click(value)
                )
                button.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

        # Create scientific buttons
        for row in range(len(scientific_buttons)):
            for col in range(len(scientific_buttons[row])):
                button_text = scientific_buttons[row][col]
                button = tk.Button(
                    self.button_frame,
                    text=button_text,
                    font=("Arial", 12),
                    bg="#444",
                    fg="white",
                    bd=0,
                    command=lambda value=button_text: self.on_click(value)
                )
                button.grid(row=row+4, column=col, sticky="nsew", padx=2, pady=2)

        # History button
        history_button = tk.Button(
            self.button_frame,
            text="HIST",
            font=("Arial", 12),
            bg="#555",
            fg="white",
            bd=0,
            command=self.show_history
        )
        history_button.grid(row=6, column=4, sticky="nsew", padx=2, pady=2)

        # Configure grid weights
        for i in range(7):  # 4 basic + 3 scientific rows
            self.button_frame.grid_rowconfigure(i, weight=1)
        for i in range(5):  # 5 columns
            self.button_frame.grid_columnconfigure(i, weight=1)

    def on_click(self, value):
        if value == "=":
            self.calculate()
        elif value == "C":
            self.clear()
        elif value == "DEL":
            self.delete_last()
        elif value == "ANS":
            self.insert_last_result()
        elif value in ["sin(", "cos(", "tan(", "log(", "ln(", "sqrt("]:
            self.expression += value
            self.update_display()
        elif value == "x²":
            self.expression += "**2"
            self.update_display()
        elif value == "xʸ":
            self.expression += "**"
            self.update_display()
        elif value in ["π", "e"]:
            self.expression += value
            self.update_display()
        else:
            self.expression += str(value)
            self.update_display()

    def calculate(self):
        try:
            result = self.operations.evaluate_expression(self.expression)
            self.last_result = str(result)
            self.history.add_calculation(self.expression, self.last_result)
            self.entry.delete(0, tk.END)
            self.entry.insert(0, self.last_result)
            self.expression = self.last_result
        except ValueError as e:
            self.entry.delete(0, tk.END)
            self.entry.insert(0, "Error")
            self.expression = ""

    def clear(self):
        self.expression = ""
        self.update_display()

    def delete_last(self):
        self.expression = self.expression[:-1]
        self.update_display()

    def insert_last_result(self):
        if self.last_result:
            self.expression += self.last_result
            self.update_display()

    def update_display(self):
        self.entry.delete(0, tk.END)
        self.entry.insert(0, self.expression)

    def show_history(self):
        """Show calculation history in a new window"""
        history_window = tk.Toplevel(self.root)
        history_window.title("Calculation History")
        history_window.geometry("400x300")
        history_window.configure(bg="#1e1e1e")

        # Create text widget for history
        text_widget = tk.Text(
            history_window,
            font=("Arial", 12),
            bg="#2d2d2d",
            fg="white",
            bd=0
        )
        text_widget.pack(expand=True, fill="both", padx=10, pady=10)

        # Add history entries
        history_entries = self.history.get_history()
        if history_entries:
            for entry in reversed(history_entries[-20:]):  # Show last 20 entries
                text_widget.insert(tk.END, f"{entry['expression']} = {entry['result']}\n")
        else:
            text_widget.insert(tk.END, "No calculations yet")

        text_widget.config(state=tk.DISABLED)

        # Clear history button
        clear_button = tk.Button(
            history_window,
            text="Clear History",
            font=("Arial", 12),
            bg="#555",
            fg="white",
            bd=0,
            command=lambda: self.clear_history(text_widget)
        )
        clear_button.pack(pady=5)

    def clear_history(self, text_widget):
        """Clear calculation history"""
        self.history.clear_history()
        text_widget.config(state=tk.NORMAL)
        text_widget.delete(1.0, tk.END)
        text_widget.insert(tk.END, "History cleared")
        text_widget.config(state=tk.DISABLED)

    def on_closing(self):
        """Save history when closing"""
        self.history.save_to_file("calculation_history.json")
        self.root.destroy()
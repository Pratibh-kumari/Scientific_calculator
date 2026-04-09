import tkinter as tk
from ui.calculator_ui import CalculatorUI


def main():
    # Create main window
    root = tk.Tk()
    root.title("Scientific Calculator")
    root.geometry("400x600")
    root.configure(bg="#1e1e1e")
    root.resizable(False, False)

    # Initialize UI
    app = CalculatorUI(root)

    # Handle window closing
    root.protocol("WM_DELETE_WINDOW", app.on_closing)

    # Run application
    root.mainloop()


if __name__ == "__main__":
    main()
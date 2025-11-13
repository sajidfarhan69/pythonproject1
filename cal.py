import tkinter as tk
import math

# Create main window
root = tk.Tk()
root.title("Calculator")
root.geometry("400x550")
root.resizable(False, False)

# Entry box
entry = tk.Entry(root, font=("Arial", 26), borderwidth=2, relief="ridge", justify="right")
entry.grid(row=0, column=0, columnspan=4, ipady=15, pady=5, padx=5)

def click(event):
    text = event.widget.cget("text")
    current = entry.get()

    if text == "=":
        try:
            # Replace special symbols
            expr = current.replace("×", "*").replace("÷", "/")
            # Evaluate
            result = str(eval(expr))
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except (SyntaxError, ZeroDivisionError, ValueError, NameError):
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    elif text == "AC":
        entry.delete(0, tk.END)

    elif text == "√":
        try:
            value = float(current) if current else 0
            result = math.sqrt(value)
            entry.delete(0, tk.END)
            entry.insert(tk.END, str(result))
        except ValueError:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    elif text == "+/-":
        if current:
            if current.startswith('-'):
                entry.delete(0)
            else:
                entry.insert(0, '-')

    elif text == "%":
        try:
            value = float(current) if current else 0
            result = value / 100
            entry.delete(0, tk.END)
            entry.insert(tk.END, str(result))
        except ValueError:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    else:
        entry.insert(tk.END, text)

# Button layout
buttons = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

# Colors
num_bg = "#4d4d4d"
op_bg = "#f39c12"
sp_bg = "#bfbfbf"
fg_color = "white"

# Create buttons
for r, row in enumerate(buttons, 1):
    for c, char in enumerate(row):
        bg = num_bg
        if char in ["÷", "×", "-", "+", "="]:
            bg = op_bg
        elif char in ["AC", "+/-", "%", "√"]:
            bg = sp_bg

        btn = tk.Button(root, text=char, font=("Arial", 18, "bold"),
                        fg=fg_color if bg != sp_bg else "black",
                        bg=bg, width=5, height=2)
        btn.grid(row=r, column=c, padx=5, pady=5)
        btn.bind("<Button-1>", click)

root.mainloop()


import tkinter as tk
import math

# Functions
def button_click(value):
    current = display_var.get()
    if current == "0" or current == "Error":
        display_var.set(value)
    else:
        display_var.set(current + value)

def clear():
    display_var.set("0")

def backspace():
    current = display_var.get()
    display_var.set(current[:-1] or "0")

def calculate():
    try:
        result = eval(display_var.get())
        display_var.set(str(result))
    except:
        display_var.set("Error")

def square_root():
    try:
        result = math.sqrt(float(display_var.get()))
        display_var.set(str(result))
    except:
        display_var.set("Error")

def square():
    try:
        num = float(display_var.get())
        display_var.set(str(num ** 2))
    except:
        display_var.set("Error")

# Main Window
root = tk.Tk()
root.title("Attractive Calculator")
root.geometry("500x550")
root.resizable(False, False)
root.config(bg="#ecf0f3")

# Display
display_var = tk.StringVar()
display_var.set("0")

display = tk.Label(
    root,
    textvariable=display_var,
    font=("Consolas", 30),
    bg="white",
    fg="#333",
    bd=10,
    relief="sunken",
    anchor="e"
)
display.pack(fill="both", padx=10, pady=15)

# Button Style
btn_config = {
    "font": ("Arial", 18),
    "width": 5,
    "height": 2,
    "bd": 0,
    "bg": "#d0d3d4",
    "fg": "#000",
    "activebackground": "#a9cce3",
    "activeforeground": "#000"
}

special_config = {
    "=": {"bg": "#5dade2", "fg": "white"},
    "C": {"bg": "#e74c3c", "fg": "white"},
    "⌫": {"bg": "#f5b041", "fg": "white"},
    "√": {"bg": "#58d68d", "fg": "white"},
    "^2": {"bg": "#58d68d", "fg": "white"},
}

# Buttons Frame
btn_frame = tk.Frame(root, bg="#ecf0f3")
btn_frame.pack()

buttons = [
    ['C', '⌫', '√', '^2'],
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+']
]

# Create Buttons Dynamically
for r, row in enumerate(buttons):
    for c, char in enumerate(row):
        action = lambda t=char: button_click(t)

        if char == "=":
            action = calculate
        elif char == "C":
            action = clear
        elif char == "⌫":
            action = backspace
        elif char == "√":
            action = square_root
        elif char == "^2":
            action = square

        style = btn_config.copy()
        if char in special_config:
            style.update(special_config[char])

        btn = tk.Button(btn_frame, text=char, command=action, **style)
        btn.grid(row=r, column=c, padx=8, pady=8)

# Run App 
root.mainloop()
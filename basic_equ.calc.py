print("Welcome to Samin_Yasar's era:")

import tkinter as tk

window = tk.Tk()
window.title("Professional Calculator")
window.geometry("350x500")

expression = ""

def press(value):
    global expression
    expression += str(value)
    equation.set(expression)

def equal():
    global expression

    try:
        result = str(eval(expression))
        equation.set(result)
        expression = result

    except:
        equation.set("Error")
        expression = ""

def clear():
    global expression
    expression = ""
    equation.set("")

equation = tk.StringVar()

entry = tk.Entry(
    window,
    textvariable=equation,
    font=("Arial", 20),
    bd=10,
    relief="ridge",
    justify="right"
)

entry.pack(fill="both", ipadx=8, pady=10, padx=10)

buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+']
]

for row in buttons:

    frame = tk.Frame(window)
    frame.pack(expand=True, fill='both')

    for button in row:

        action = lambda x=button: press(x)

        if button == "=":
            btn = tk.Button(
                frame,
                text=button,
                font=("Arial", 18),
                command=equal
            )

        else:
            btn = tk.Button(
                frame,
                text=button,
                font=("Arial", 18),
                command=action
            )

        btn.pack(side='left', expand=True, fill='both')

clear_btn = tk.Button(
    window,
    text="CLEAR",
    font=("Arial", 18),
    command=clear
)

clear_btn.pack(fill='both', padx=10, pady=10)

window.mainloop()
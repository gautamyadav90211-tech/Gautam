
import tkinter as tk

calculation = ""

def add_to_calculation(symbol):
    global calculation
    calculation += str(symbol)

    text_result.delete("1.0", "end")
    text_result.insert("1.0", calculation)


def evaluate_calculation():
    global calculation

    try:
        result = str(eval(calculation))

        text_result.delete("1.0", "end")
        text_result.insert("1.0", result)

        calculation = result

    except Exception:
        text_result.delete("1.0", "end")
        text_result.insert("1.0", "Error")
        calculation = ""


def clear_field():
    global calculation
    calculation = ""
    text_result.delete("1.0", "end")


root = tk.Tk()
root.title("My Calculator")
root.geometry("350x400")

text_result = tk.Text(
    root,
    height=2,
    width=16,
    font=("Arial", 24)
)
text_result.grid(row=0, column=0, columnspan=4)

buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("C", 4, 0), ("0", 4, 1), ("=", 4, 2), ("+", 4, 3)
]

for text, row, column in buttons:
    if text == "C":
        command = clear_field
    elif text == "=":
        command = evaluate_calculation
    else:
        command = lambda value=text: add_to_calculation(value)

    tk.Button(
        root,
        text=text,
        width=5,
        height=2,
        font=("Arial", 16),
        command=command
    ).grid(row=row, column=column)

root.mainloop()

import tkinter as tk


def calculate():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        action = action_var.get()

        if action == "+":
            result = num1 + num2
        elif action == "-":
            result = num1 - num2
        elif action == "*":
            result = num1 * num2
        elif action == "/":
            result = num1 / num2
        elif action == "^":
            result = pow(num1, num2)
        else:
            result = "Pick an operation"

        result_label.config(text=f"Result: {result}")
    except ValueError:
        result_label.config(text="Enter valid numbers!")
    except ZeroDivisionError:
        result_label.config(text="Can't divide by zero!")


def set_action(op):
    action_var.set(op)
    for btn in op_buttons.values():
        btn.config(relief=tk.RAISED, bg=default_btn_bg)
    op_buttons[op].config(relief=tk.SUNKEN, bg="lightblue")


# --- Window setup ---
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x350")
root.resizable(False, False)

tk.Label(root, text="Calculator", font=("Arial", 16, "bold")).pack(pady=10)

# Number inputs
frame_inputs = tk.Frame(root)
frame_inputs.pack(pady=5)

tk.Label(frame_inputs, text="Number 1:").grid(row=0, column=0, padx=5, pady=5)
entry1 = tk.Entry(frame_inputs, width=15)
entry1.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_inputs, text="Number 2:").grid(row=1, column=0, padx=5, pady=5)
entry2 = tk.Entry(frame_inputs, width=15)
entry2.grid(row=1, column=1, padx=5, pady=5)

# Operation buttons
action_var = tk.StringVar(value="+")
frame_ops = tk.Frame(root)
frame_ops.pack(pady=10)

op_buttons = {}
for i, op in enumerate(["+", "-", "*", "/", "^"]):
    btn = tk.Button(frame_ops, text=op, width=4, command=lambda o=op: set_action(o))
    btn.grid(row=0, column=i, padx=3)
    op_buttons[op] = btn

default_btn_bg = op_buttons["+"].cget("bg")  # grab the real default color for this OS
set_action("+")  # default selected

# Calculate button
tk.Button(root, text="Calculae", command=calculate, bg="lightgreen", width=15).pack(
    pady=15
)

# Result label
result_label = tk.Label(root, text="Result: ", font=("Arial", 12))
result_label.pack(pady=10)

root.mainloop()

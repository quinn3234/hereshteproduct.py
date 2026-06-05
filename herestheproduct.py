import tkinter as tk
def calculate_product():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        product = num1 * num2
        result_box.delete(0, tk.END)
        result_box.insert(0, f"Product: {product}")
    except ValueError:
        result_box.delete(0, tk.END)
        result_box.insert(0, "Invalid input")
window = tk.Tk()
window.title("Getting Started with Widgets")
window.geometry("400x300")
desc_label = tk.Label(window, text="This application multiplies two numbers entered by the user.")
desc_label.pack(pady=10)
label_num1 = tk.Label(window, text="Enter first number:")
label_num1.pack()
entry_num1 = tk.Entry(window)
entry_num1.pack()
label_num2 = tk.Label(window, text="Enter second number:")
label_num2.pack()
entry_num2 = tk.Entry(window)
entry_num2.pack()
calc_button = tk.Button(window, text="Calculate Product", command=calculate_product)
calc_button.pack(pady=10)
result_box = tk.Entry(window, width=30)
result_box.pack(pady=5)
window.mainloop()

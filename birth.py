import tkinter as tk
from tkinter import messagebox
from datetime import datetime

def calculate_age():
    try:
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())
        birth_date = datetime(year, month, day)
        today = datetime.today()
        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
        result_label.config(text=f"Your age is: {age} years")
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter valid numbers for date, month, and year.")

root = tk.Tk()
root.title("Age Calculator")

tk.Label(root, text="Enter Date of Birth").grid(row=0, column=1, pady=10)

tk.Label(root, text="Day:").grid(row=1, column=0, padx=5, pady=5)
day_entry = tk.Entry(root)
day_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Label(root, text="Month:").grid(row=2, column=0, padx=5, pady=5)
month_entry = tk.Entry(root)
month_entry.grid(row=2, column=1, padx=5, pady=5)

tk.Label(root, text="Year:").grid(row=3, column=0, padx=5, pady=5)
year_entry = tk.Entry(root)
year_entry.grid(row=3, column=1, padx=5, pady=5)

calc_button = tk.Button(root, text="Calculate Age", command=calculate_age)
calc_button.grid(row=4, column=1, pady=10)

result_label = tk.Label(root, text="")
result_label.grid(row=5, column=1, pady=10)

root.mainloop()
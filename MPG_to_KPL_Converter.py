
# Purpose: What does the program do?- This program makes a GUI of a converter that converts miles per gallon to kilometers per liter

import tkinter as tk
from tkinter.simpledialog import askfloat

# 1 mpg = 0.425143707 km/l
mpg_to_kpl = 0.425143707


#creates a window
import tkinter
top = tkinter.Tk()
top.title("MPG to KPL Converter")

def conversion(event=None):

    try:
        mpg = float(input_num.get())
        kpl = mpg * mpg_to_kpl                # does the  conversion
        result.set(f"{kpl:.5f} km/l")         # puts the result in 5 decimal places
    except ValueError:
        result.set("")


label = tk.Label(top, text="Enter Miles per Gallon: ")
label.grid(row=0, column=0, padx=10, pady=10)

input_num = tk.Entry(top)
input_num.grid(row=0, column=1, padx=10, pady=10)

result = tk.StringVar() #prints the conversion
result_label = tk.Label(top, textvariable=result, fg="black", font=("Arial", 12))
result_label.grid(row=1, column=0, columnspan=2, padx=10, pady=10)

#makes sure it converts automatically
input_num.bind("<KeyRelease>", conversion)

#runs the program
top.mainloop()
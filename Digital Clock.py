import tkinter as tk
from time import strftime

root = tk.Tk()
root.title("Digital Clock")


def time():
    string = strftime('%H:%M:%S %p \n %D')
    # %p samll later use
    label.config(text=string)
    label.after(1000, time)


label = tk.Label (root, font=('calibri', 50, 'bold'), background='red', foreground='black')
#Label ar L Capital laater
label.pack(anchor="center")
time()
root.mainloop()
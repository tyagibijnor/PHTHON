## Python Tkinter
import tkinter as tk

window = tk.Tk()
window.title("My Application")
window.minsize(width=400, height=300)

label = tk.Label(text="Hello, Navneet \n\n Have a nice day!!Tkinter!")
label.pack(side="top", padx=10, pady=10,expand=True, fill="both")
label.config(font=( "Arial", 12, "bold"), fg="blue", bg="yellow")
window.mainloop()

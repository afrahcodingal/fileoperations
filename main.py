#make a simple form using tkinter 
import tkinter as tk
from tkinter import messagebox,ttk
root=tk.Tk()
root.geometry("400x400")
root.title("Simple Form")
root.configure(bg="lightblue")
#labels
label1=tk.Label(root,text="Name:",bg="lightblue")
label1.pack(pady=10)
entry1=tk.Entry(root)
entry1.pack(pady=10)
label2=tk.Label(root,text="Email:",bg="lightblue")
label2.pack(pady=10)
entry2=tk.Entry(root)
entry2.pack(pady=10)
label3=tk.Label(root,text="Age:",bg="lightblue")
label3.pack(pady=10)
entry3=tk.Entry(root)
entry3.pack(pady=10)
#function to get the values
def get_values():
    name=entry1.get()
    email=entry2.get()
    age=entry3.get()
    messagebox.showinfo("Form Data",f"Name: {name}\nEmail: {email}\nAge: {age}")
#submit button
submit_button=tk.Button(root,text="Submit",command=get_values)

submit_button.pack(pady=20)
root.mainloop()

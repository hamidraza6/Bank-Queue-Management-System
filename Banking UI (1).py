from tkinter import *
from tkinter import messagebox
from datetime import datetime

queue = []
file_name = "bank_records.txt"

# Function to write data to file
def save_to_file(action, name):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(file_name, "a") as f:
        f.write(f"{time} - {action}: {name}\n")

# Add Customer
def add_customer():
    name = entry_name.get()
    if name == "":
        messagebox.showwarning("Warning", "Enter customer name")
    else:
        queue.append(name)
        listbox_queue.insert(END, name)
        save_to_file("Added to Queue", name)
        entry_name.delete(0, END)

# Serve Customer
def serve_customer():
    if len(queue) == 0:
        messagebox.showinfo("Info", "No customers to serve")
    else:
        served = queue.pop(0)
        listbox_queue.delete(0)
        save_to_file("Served", served)
        messagebox.showinfo("Served", f"{served} has been served")

# Next Customer
def next_customer():
    if len(queue) == 0:
        messagebox.showinfo("Info", "Queue is empty")
    else:
        messagebox.showinfo("Next", f"Next customer: {queue[0]}")

# UI Window Design
root = Tk()
root.title("Bank Queue System")
root.geometry("420x450")
root.config(bg="#e6f2ff")

Label(root, text="🏦 Bank Queue System", font=("Arial", 18, "bold"),
      bg="#0059b3", fg="white", pady=10).pack(fill=X)

entry_name = Entry(root, width=28, font=("Arial", 12))
entry_name.pack(pady=10)

btn_style = {"width": 22, "font": ("Arial", 11, "bold"), "pady": 5}

Button(root, text="Add Customer", command=add_customer, bg="#4da6ff", fg="white", **btn_style).pack(pady=3)
Button(root, text="Serve Customer", command=serve_customer, bg="#0080ff", fg="white", **btn_style).pack(pady=3)
Button(root, text="Next Customer", command=next_customer, bg="#0059b3", fg="white", **btn_style).pack(pady=3)

Label(root, text="Queue List", font=("Arial", 12, "bold"), bg="#e6f2ff").pack(pady=5)

listbox_queue = Listbox(root, width=32, height=10, font=("Arial", 11), bg="#f2f2f2")
listbox_queue.pack()

root.mainloop()

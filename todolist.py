import tkinter as tk
from tkinter import messagebox
import json

def add_task():
    task = entry.get()
    if task:
        listbox.insert(tk.END, "☐ " + task)
        entry.delete(0, tk.END)
        save_tasks()
    else:
        messagebox.showwarning("Warning", "Enter a task!")

def delete_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
        save_tasks()
    except:
        messagebox.showwarning("Warning", "Select a task!")

def toggle_done():
    try:
        index = listbox.curselection()[0]
        task = listbox.get(index)

        if task.startswith("☐"):
            task = task.replace("☐", "✔", 1)
        else:
            task = task.replace("✔", "☐", 1)

        listbox.delete(index)
        listbox.insert(index, task)
        save_tasks()
    except:
        messagebox.showwarning("Warning", "Select a task!")

def edit_task():
    try:
        index = listbox.curselection()[0]
        task = listbox.get(index)[2:]
        entry.delete(0, tk.END)
        entry.insert(0, task)
        listbox.delete(index)
        save_tasks()
    except:
        messagebox.showwarning("Warning", "Select a task!")

def save_tasks():
    tasks = listbox.get(0, tk.END)
    with open("tasks.json", "w") as f:
        json.dump(tasks, f)

def load_tasks():
    try:
        with open("tasks.json", "r") as f:
            tasks = json.load(f)
            for task in tasks:
                listbox.insert(tk.END, task)
    except:
        pass

root = tk.Tk()
root.title("Pro To-Do App")
root.geometry("400x500")
root.configure(bg="#1e1e1e")

entry = tk.Entry(root, font=("Arial", 14), bg="#2d2d2d", fg="white", insertbackground="white")
entry.pack(pady=10, padx=10, fill="x")

frame = tk.Frame(root)
frame.pack(padx=10, pady=10, fill="both", expand=True)

listbox = tk.Listbox(
    frame,
    font=("Arial", 12),
    bg="#2d2d2d",
    fg="white",
    selectbackground="#444",
    activestyle="none"
)
listbox.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side="right", fill="y")

listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)

btn_frame = tk.Frame(root, bg="#1e1e1e")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add", width=10, command=add_task).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Delete", width=10, command=delete_task).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Done", width=10, command=toggle_done).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Edit", width=10, command=edit_task).grid(row=1, column=0, columnspan=3, pady=5)

load_tasks()

root.mainloop()
import tkinter as tk
from tkinter import messagebox

# Add a new task
def add_task():
    task = task_entry.get()
    if task != "":
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task.")

# Delete the selected task
def delete_task():
    try:
        selected = task_listbox.curselection()
        task_listbox.delete(selected)
    except:
        messagebox.showwarning("Warning", "Please select a task to delete.")

# Clear all tasks
def clear_tasks():
    task_listbox.delete(0, tk.END)

# Create main window
root = tk.Tk()
root.title("To-Do List")
root.geometry("400x400")

# Input field
task_entry = tk.Entry(root, width=30)
task_entry.pack(pady=10)

# Buttons
add_button = tk.Button(root, text="Add Task", width=15, command=add_task)
add_button.pack(pady=5)

delete_button = tk.Button(root, text="Delete Task", width=15, command=delete_task)
delete_button.pack(pady=5)

clear_button = tk.Button(root, text="Clear All Tasks", width=15, command=clear_tasks)
clear_button.pack(pady=5)

# Task list display
task_listbox = tk.Listbox(root, width=40, height=10, selectmode=tk.SINGLE)
task_listbox.pack(pady=10)

# Run the app
root.mainloop()

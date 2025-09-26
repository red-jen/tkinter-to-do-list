import tkinter as tk
from tkinter import messagebox
from core import add_todo, get_all_todos, update_todo_status, delete_todo, update_task_details

root = tk.Tk()
root.title('To-Do List')
root.geometry("1500x900")

# Create a canvas and a scrollbar
canvas = tk.Canvas(root)
scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas)

# Configure the canvas
scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)
canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

# Pack the canvas and scrollbar
canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Functions
def add_task():
    title = title_entry.get().strip()
    description = description_entry.get().strip()
    status = selected_status.get()
    priority_label = selected_priority.get()
    priority = priority_values[priority_label]
    
    if not title:
        messagebox.showwarning("Warning", "Task title cannot be empty!")
        return

    try:
        add_todo(title, description, status, priority)
        title_entry.delete(0, tk.END)
        description_entry.delete(0, tk.END)
        selected_priority.set(priority_options[0])
        selected_status.set(status_options[0])
        load_tasks()
    except Exception as e:
        messagebox.showerror("Error", f"Failed to add task: {str(e)}")

def load_tasks():
    task_listbox.delete(0, tk.END)  # Clear the Listbox
    tasks = get_all_todos()  # Fetch all tasks from the database
    for task in tasks:
        task_id, name, description, status, priority = task
        priority_label = [k for k, v in priority_values.items() if v == priority][0] if priority in priority_values.values() else f"P{priority+1}"
        display_text = f"{name} - {description} [Priority: {priority_label}] [{status}]"
        task_listbox.insert(tk.END, display_text)

def select_task():
    global selected_task_id
    try:
        # Get the selected task index
        selected_index = task_listbox.curselection()[0]
        tasks = get_all_todos()
        selected_task = tasks[selected_index]

        # Extract task details
        selected_task_id, name, description, status, priority = selected_task

        # Populate the entry fields with the selected task's data
        title_entry.delete(0, tk.END)
        title_entry.insert(0, name)
        description_entry.delete(0, tk.END)
        description_entry.insert(0, description)
        selected_status.set(status)
        priority_label = [k for k, v in priority_values.items() if v == priority][0] if priority in priority_values.values() else priority_options[0]
        selected_priority.set(priority_label)
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to update!")
def update_task():
    global selected_task_id
    if selected_task_id is None:
        messagebox.showwarning("Warning","No task selected for updating")
        return
    title = title_entry.get().strip()
    description = description_entry.get().strip()
    status = selected_status.get()
    priority_label = selected_priority.get()
    priority = priority_values[priority_label]
    
    if not title:
        messagebox.showwarning("Warning","Task title cannot be empty")
        return
    try:
        # Update task details (name, description, priority)
        update_task_details(selected_task_id, title, description, priority)
        # Update task status
        update_todo_status(selected_task_id, status)
        
        # Clear the input fields
        title_entry.delete(0, tk.END)
        description_entry.delete(0, tk.END)
        selected_status.set(status_options[0])
        selected_priority.set(priority_options[0])
        selected_task_id = None  # Reset the selected task ID
        load_tasks()
        messagebox.showinfo("Success", "Task updated successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to update task: {str(e)}")

# Add widgets to the scrollable frame
tk.Label(scrollable_frame, text="To-Do List", font=('Arial', 16, 'bold')).pack(pady=10)

tk.Label(scrollable_frame, text="Title: ", font=('Arial', 12)).pack(anchor='w', padx=20)
title_entry = tk.Entry(scrollable_frame, width=40, font=('Arial', 12))
title_entry.pack(pady=5)

tk.Label(scrollable_frame, text="Description:", font=('Arial', 12)).pack(anchor='w', padx=20)
description_entry = tk.Entry(scrollable_frame, width=40, font=('Arial', 12))
description_entry.pack(pady=5)

tk.Label(scrollable_frame, text="Priority:", font=('Arial', 12)).pack(anchor='w', padx=20)
priority_options = ['P1', 'P2', 'P3']
priority_values = {'P1': 0, 'P2': 1, 'P3': 2}
selected_priority = tk.StringVar()
selected_priority.set(priority_options[0])
priority_entry = tk.OptionMenu(scrollable_frame, selected_priority, *priority_options)
priority_entry.pack(pady=5)

status_options = ['pending', 'in_progress', 'done']

selected_status = tk.StringVar()
selected_status.set(status_options[0])
tk.Label(scrollable_frame, text="Status:", font=('Arial', 12)).pack(anchor='w', padx=20)
status_entry = tk.OptionMenu(scrollable_frame, selected_status, *status_options)
status_entry.pack(pady=5)



tk.Button(scrollable_frame, text="Add Task", bg="green", command=add_task, fg="white").pack(pady=10)

task_listbox = tk.Listbox(scrollable_frame, width=50, height=10, font=('Arial', 10))
task_listbox.pack(pady=10)

# selected_index = task_listbox.curselection()[0]
# tasks = get_all_todos()
# selected_task = tasks[selected_index]
tk.Label(scrollable_frame, text="{select_task}", font=('Arial', 12)).pack(anchor='w', padx=20)
button_frame = tk.Frame(scrollable_frame)
button_frame.pack(pady=10)

tk.Button(button_frame, text="Delete", bg="red", fg="white").pack(side='left', padx=5)

tk.Button(button_frame, text="Select Task", bg="orange", fg="white", command=select_task).pack(side='left', padx=5)
tk.Button(button_frame, text="Update Task", bg="blue", fg="white", command=update_task).pack(side='left', padx=5)

# Run app
load_tasks()
root.mainloop()
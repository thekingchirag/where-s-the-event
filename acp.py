# Import necessary libraries
from tkinter import *
from tkinter import messagebox

# Create main window
window = Tk()
window.title("After-School Routine Checker")
window.geometry("300x250")
bg_color = "lightblue"
window.configure(bg=bg_color)

# 1. Display the last character typed
def handle_keypress(event):
    if event.char:
        char_label.config(text="Last char: " + event.char)

# 2. React to a mouse click on the routine area
def handle_click(event):
    routine_area.config(text="Routine area clicked!", bg="lightgreen")

# 3. Show warning if empty, or show next task
def check_task():
    task = entry.get().strip()
    if task == "":
        messagebox.showwarning("Warning", "No task entered!")
    else:
        next_task_label.config(text="Next task: " + task)
        entry.delete(0, END)

# Widgets
entry = Entry(window)
entry.pack(pady=5)

char_label = Label(window, text="Last char: None")
char_label.pack(pady=5)

routine_area = Label(window, text="Click Routine Area", bg="pink", width=25, height=2)
routine_area.pack(pady=5)

button = Button(window, text="Show Next Task", command=check_task)
button.pack(pady=5)

next_task_label = Label(window, text="Next task: None")
next_task_label.pack(pady=5)

# Bindings
window.bind("<Key>", handle_keypress)
routine_area.bind("<Button-1>", handle_click)

# Start main loop
window.mainloop()
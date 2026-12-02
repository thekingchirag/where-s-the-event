# Import  necessary libraries
from tkinter import *
# Create window
window = Tk()
window.title("Event handler")
window.geometry("200x200")
# Event Handler for Keypress
def handle_keypress(event):
    """Print the character associated to the key pressed"""
    print(event.char)

#Bind keypress event to the handl_keypress()
window.bind("<Key>", handle_keypress)

#Event handler for button click
def handle_click():
    print("\nThe button was clicked")

button = Button(text="Click Me")
button.pack()

# Bind click event to the handle_click()
button.bind("<Button-1>",handle_click)

window.mainloop()
# Import neccessary libraries
from tkinter import *
from tkinter import messagebox

# setup Tkinter window
root = Tk()
root.title("Message Box ")
root.geometry("200x200")

# Function for Displaying Warning Message
# This will be called once the button is clicked
# messagebox.showwarning("Window Name", "Text to be displayed")
def msg():
    messagebox.showwarning("Alert!!", "Virus Threat")
    messagebox.showinfo("Alert!!", "Virus Threat")
    messagebox.showerror("Alert!!", "Virus Threat")
    messagebox.askquestion("Alert!!", "Virus Threat")
    messagebox.askokcancel("Alert!!", "Virus Threat")
    messagebox.askyesno("Alert!!", "Virus Threat")
    messagebox.askretrycancel("Alert!!", "Virus Threat")

# Adding Button Widget to Window
button = Button(root, text="Scan for Virus", command=msg)
button.place(x=40, y=80)
#Entering main event loop
root.mainloop()
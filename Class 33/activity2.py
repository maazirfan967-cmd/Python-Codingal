# Step 1: Import everything from tkinter, and also import date from datetime to display today's date.
from tkinter import *
from datetime import date
root = Tk()
root.title("Message display")
root.geometry('400x300')
lbl = Label(text = "Hey There!",fg = "black",bg = "red",height = 1,width = 250)
lbl.pack()
name_lbl = Label(text = "Enter your full name:",fg  = "blue",bg = "green",height = 1,width = 300)
name_lbl.pack()
name_entry = Entry()
name_entry.pack()
text_box = Text(height = 3)
text_box.pack()
def display():
    name = name_entry.get()
    global greeting
    greeting = "Hello "+name+"\n"
    text_box.insert(END,greeting)
    text_box.insert(END,date.today())
button = Button(text = "Start",command = display,height = 2,fg = "purple",bg = "green")
button.pack()
root.mainloop()
# Step 2: Create the main window using root = Tk(), then set its title and size with root.title(...) and root.geometry(...).

# Step 3: Create a Label lbl with the text "Hey There!" and its own foreground color, background color, height, and width.

# Step 4: Create a Label name_lbl asking the user for their full name.

# Step 5: Create an Entry widget name_entry as a text box for the user to type their name into.

# Step 6: Define a function display() that reads name_entry.get(), builds a greeting and welcome message, and uses a global variable named message.

# Step 7: Inside display(), insert the greeting, message, and today's date into the text box using text_box.insert(END, ...).

# Step 8: Create a Text widget text_box to display the output messages.

# Step 9: Create a Button widget btn with the text "Begin" and command=display, so clicking it calls the display() function.

# Step 10: Arrange every widget in the window - lbl, name_lbl, name_entry, btn, and text_box - using pack().

# Step 11: Start the GUI event loop using root.mainloop(), so the window stays open and responds to user actions.
# Step 1: Import everything from tkinter and create the main window with a title and 400x400 size.
from tkinter import *
window = Tk()
window.title("Login form")
window.geometry('400x400')
frame = Frame(master = window, height = 225, width = 225, bg = "yellow")
name_lbl = Label(frame, text = "Name:",fg = "white", bg = "black")
Email_lbl = Label(frame, text = "Email ID:",fg = "white", bg = "black")
Password_lbl = Label(frame, text = "Password:",fg = "white", bg = "black")
name_entry = Entry(frame)
Email_entry = Entry(frame)
Password_entry = Entry(frame,show="#")
def display():
    name = name_entry.get()
    global greeting_message
    greeting_message = "Hello "+name+"\n"+"Congratulations on your new account!"
    textbox.insert(END, greeting_message)
textbox = Text()
btn = Button(text = "Login", command = display)
frame.place(x=50,y=50)
name_lbl.place(x=60,y=50)
name_entry.place(x=110,y=50)
Email_lbl.place(x=50,y=80)
Email_entry.place(x=110,y=80)
Password_lbl.place(x=50,y=110)
Password_entry.place(x=110,y=110)
btn.place(x=130,y=190)
textbox.place(x=50,y=220)
window.mainloop()
# Step 2: Create a Frame to organize the form, and three Labels for Full Name, Email Id, and Enter Password.

# Step 3: Create three Entry widgets - name_entry, email_entry, and pass_entry with show="*" for the hidden password.

# Step 4: Define display(): read name_entry.get(), build a greeting message, and insert it into a Text widget named textbox.

# Step 5: Create the textbox itself and a Button labeled "Create Account" with command=display.

# Step 6: Place every widget - the frame, labels, entries, button, and textbox - at its own exact x, y position.

# Step 7: Call root.mainloop() to keep the login window open and responsive.
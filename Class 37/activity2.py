# Step 1: Import everything from tkinter, import messagebox from tkinter for popups, and import Image and ImageTk from PIL to load images.
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
window = Tk()
window.title("Currency Denomination Calculator")
window.geometry('400x400')
background = Image.open("C:/Users/ersab/Downloads/tally_background.jpg")
background = background.resize((400,400))
image = ImageTk.PhotoImage(background)
lbl = Label(window, image = image)
lbl.place(x=0,y=0)
lbl_welcome = Label(window, text = "Welcome to the Currency Denomination Calculater!")
lbl_welcome.place(x=50,y=350)
def msg():
    message = messagebox.showinfo("Are you sure you want to calculate the demnominations?")
    if message == "ok":
        topwin()
button = Button(window, text = "Let's get started!", command  = msg)
button.place(x=150,y=370)
def topwin():
    top = Toplevel()
    top.title("Currency Denomination Calculator")
    top.geometry('400x400')
    lbl_amount = Label(top, text = "Enter total amount:")
    lbl_amount.place(x=50,y=50)
    entry_amount = Entry(top)
    entry_amount.place(x=200,y=50)
    lbl1 = Label(top, text = "1000")
    lbl1.place(x=50,y=100)
    lbl2 = Label(top, text = "500")
    lbl2.place(x=50,y=150)
    lbl3 = Label(top, text = "100")
    lbl3.place(x=50,y=200)
    entry1 = Entry(top)
    entry1.place(x=200,y=100)
    entry2 = Entry(top)
    entry2.place(x=200,y=150)
    entry3 = Entry(top)
    entry3.place(x=200,y=200)
    def calculator():
        try:
            amount = int(entry_amount.get())
            num_1000 = amount // 1000
            amount = amount % 1000
            num_500 = amount // 500
            amount = amount % 500
            num_100 = amount // 100
            entry1.delete(0, END)
            entry1.insert(0, str(num_1000))
            entry2.delete(0, END)
            entry2.insert(0, str(num_500))
            entry3.delete(0, END)
            entry3.insert(0, str(num_100))
        except ValueError:
            messagebox.showerror("Enter a valid number")
    button_calculate = Button(top, text = "Calculate", command = calculator)
    button_calculate.place(x=150,y=250)
    top.mainloop()
window.mainloop()
# Step 2: Create the main window using root = Tk(), then set its title, background color, and size.

# Step 3: Load "app_img.jpg" with Image.open(), resize it to (300, 300), and convert it with ImageTk.PhotoImage() so it can be shown in a Label.

# Step 4: Add a welcome label below the image with a greeting message.

# Step 5: Define a function msg() that shows a messagebox.showinfo() popup asking if the user wants to calculate denominations, then calls topwin() if they click OK.

# Step 6: Create a button with the text "Let's get started!" and command=msg, then place it near the bottom of the window.

# Step 7: Define a function topwin() to open a new Toplevel window for the calculator.

# Step 8: Inside topwin(), set the new window's title, background color, and size.

# Step 9: Add a label asking the user to "Enter total amount" and an Entry box for typing it.

# Step 10: Add a heading label plus labels and Entry boxes (t1, t2, t3) to display the denomination counts for 2000, 500, and 100.

# Step 11: Inside topwin(), define a nested function calculator() that tries to convert the entered amount to an integer.

# Step 12: Inside calculator(), use // and % repeatedly to find the number of 2000, 500, and 100 notes, then clear and insert the results into t1, t2, and t3.

# Step 13: Inside calculator(), if the input isn't a valid number, show an error popup using messagebox.showerror().

# Step 14: Create a "Calculate" button with command=calculator, then place every widget in the top window using .place().

# Step 15: Start the event loop for the top window using top.mainloop(), then the main GUI event loop using root.mainloop().
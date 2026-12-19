# Step 1: Import everything from tkinter, plus askopenfilename and asksaveasfilename from tkinter.filedialog.
from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename
window = Tk()
window.title("Codingal's Text Editor")
window.geometry('600x500')
window.rowconfigure(0, minsize = 600, weight = 1)
window.columnconfigure(1, minsize = 600, weight = 1)
text_edit = Text(window)
def open_file():
    file_path = askopenfilename(filetypes = [("Text Files","*.txt"),("All Files","*.*")])
    if not file_path:
        return
    text_edit.delete(1.0, END)
    with open (file_path,"r") as input_file:
        text = input_file.read()
        text_edit.insert(END, text)
        input_file.close()
    window.title(f"Codingal's Text Editor-{file_path}")
def save_file():
    file_path = asksaveasfilename(defaultextension = "txt", filetypes = [("Text Files","*.txt"),("All Files","*.*")])
    if not file_path:
        return
    with open (file_path,"w") as output_file:
        text = text_edit.get(1.0,END)
        output_file.write(text)
    window.title(f"Codingal's Text Editor-{file_path}")
fr_button = Frame(master = window, relief = RAISED, bd = 2)
button_open = Button(fr_button, text = "Open", command = open_file)
button_save = Button(fr_button, text = "Save as...", command = save_file)
button_open.grid(row = 0, column = 0, sticky = "nsew")
button_save.grid(row = 0, column = 1, sticky = "nsew")
text_edit.grid(row = 0, column = 1, sticky = "nsew")
fr_button.grid(row = 0, column = 0, sticky = "ns")
window.mainloop()
# Step 2: Create the main window with Tk(), set its title and 600x500 size, and configure the grid to expand.

# Step 3: Define open_file(): call askopenfilename() to choose a file, returning early if nothing was chosen.

# Step 4: Inside open_file(), clear the editor with delete(1.0, END), read the file, then insert its text with insert(END, text).

# Step 5: Update the window's title to show the newly opened file's path.

# Step 6: Define save_file(): call asksaveasfilename() to choose a save location, returning early if nothing was chosen.

# Step 7: Inside save_file(), get the editor's current text with get(1.0, END), then write it to the chosen file.

# Step 8: Update the window's title again to show the newly saved file's path.

# Step 9: Create the Text widget, the button frame, and an Open and a Save As button, wiring each button's command to its matching function.

# Step 10: Arrange everything with grid(), then call window.mainloop() to start the application.
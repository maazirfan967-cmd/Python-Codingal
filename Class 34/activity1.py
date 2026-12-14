# Step 1: Import everything from tkinter and create the main window with a title and 250x300 size.
from tkinter import *
window = Tk()
window.title("Number Pallet")
window.geometry('300x250')
nums = [[1,2,3],[4,5,6],[7,8,9],['#',0,'*']]
for i in range(0,4):
    window.columnconfigure(i, weight = 1, minsize = 75)
    window.rowconfigure(i, weight = 1, minsize = 50)
    for j in range(0,3):
        frame = Frame(master = window, relief = SUNKEN, borderwidth = 2)
        frame.grid(row = i, column = j)
        lbl = Label(master = frame, text = nums[i][j], bg = "red")
        lbl.pack()
window.mainloop()
# Step 2: Store the keypad's numbers and symbols in a 2D list named nums, one inner list per row.

# Step 3: Start an outer loop with i from 0 to 3, one pass per row.

# Step 4: Configure that row's column and row sizing with columnconfigure() and rowconfigure() so cells resize evenly.

# Step 5: Start an inner loop with j from 0 to 2, one pass per column.

# Step 6: Create a Frame with relief=SUNKEN and borderwidth=1, then place it with frame.grid(row=i, column=j).

# Step 7: Create a Label inside that frame showing nums[i][j], then pack() it with padding.

# Step 8: Call root.mainloop() to keep the keypad window open.
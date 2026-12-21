from tkinter import *
from tkinter import messagebox
window = Tk()
window.title("Reading Schedule Planner")
window.geometry('500x300')
heading = Label(window,text="Reading Schedule Planner")
heading.pack()
instruction = Label(window,text="Create a simple reading schedule plan.")
instruction.pack()
def topwin():
    top = Toplevel(window)
    top.title("Create Reading Plan")
    top.geometry('300x300')
    pages_label = Label(top,text="Enter total number of pages:",)
    pages_entry = Entry(top)
    daily_label = Label(top,text="Enter pages you can read each day:",)
    daily_entry = Entry(top)
    result_label = Label(top,text="Your Reading Plan")
    days_label = Label(top,text="Complete reading days:")
    remaining_label = Label(top,text="Pages remaining:")
    days_entry = Entry(top)
    remaining_entry = Entry(top)
    def calculate_plan():
        try:
            total_pages = int(pages_entry.get())
            pages_per_day = int(daily_entry.get())
            if total_pages <= 0 or pages_per_day <= 0:
                messagebox.showerror("Invalid Input","Please enter numbers greater than zero.")
                return
            complete_days = total_pages // pages_per_day
            remaining_pages = total_pages % pages_per_day
            days_entry.delete(0, END)
            remaining_entry.delete(0, END)
            days_entry.insert(END, str(complete_days))
            remaining_entry.insert(END, str(remaining_pages))
        except ValueError:
            messagebox.showerror("Invalid Input","Please enter valid whole numbers.")
    calculate_button = Button(top,text="Create Plan",command=calculate_plan)
    pages_label.place(x=20, y=40)
    pages_entry.place(x=240, y=40)
    daily_label.place(x=20, y=90)
    daily_entry.place(x=240, y=90)
    calculate_button.place(x=155, y=135)
    result_label.place(x=145, y=185)
    days_label.place(x=20, y=235)
    days_entry.place(x=240, y=235)
    remaining_label.place(x=20, y=275)
    remaining_entry.place(x=240, y=275)
start_button = Button(window,text="Create My Reading Plan",command=topwin,)
start_button.pack()
window.mainloop()
from tkinter import *
root = Tk()
root.geometry("800x800")
root.config(background="#B75200")
root.title("degrees to farenheit calculator")
def calculate():
    degrees = float(entry.get())
    farenheit = float(degrees*1.8)
    output.config(text="°F" +str(farenheit+32))


    
    

Title = Label(root,text="degrees to farenheit calculator",font=("Arial",43))
Title.grid(row=1,column=0)
enter_here = Label(root,text="Enter degrees here:",font=("Arial",43))
enter_here.grid(row=2,column=0)
entry = Entry(root,font=("serif",50))
entry.grid(row=3,column=0)
button = Button(root,font=("Arial",60),text="enter here",command=calculate)
button.grid(row=4,column=0)
output = Label(root,text="                     ",font=("Arial",43))
output.grid(row=5,column=0)



























































































root.mainloop()
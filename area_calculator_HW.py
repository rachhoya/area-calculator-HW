from tkinter import *

window=Tk()
window.geometry("500x250")
window.config(background="pink")
window.title("area calculator")

def calculate_area():
    length=int(entry1.get())
    width=int(entry2.get())
    answer=length*width
    area=Label(window,text="Area:" + str(answer),font=("Arial",13))
    area.place(x=30,y=180)

l=Label(window,text="Length",font=("Arial",13,"bold"))
l.place(x=30,y=30)

entry1=Entry(window,width=20,font=("Arial",13))
entry1.place(x=100,y=30)

w=Label(window,text="Width",font=("Arial",13,"bold"))
w.place(x=30,y=70)

entry2=Entry(window,width=20,font=("Arial",13))
entry2.place(x=90,y=70)

calculate=Button(window,text="Calculate area",font=("Arial",13),relief="raised",command=calculate_area)
calculate.place(x=30,y=120)

window.mainloop()
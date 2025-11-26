from tkinter import *
import random
import string
char1=string.ascii_lowercase+string.ascii_uppercase+string.digits
char2=string.punctuation+string.ascii_lowercase+string.digits+string.ascii_uppercase

def normal_pass():
    try:
     n=int(ent.get())
     pas=""
     if n>4:
      for i in range(n):
        pas+=random.choice(char1)
      res.config(text=f"{pas}",fg="green2")
      ent.delete(0,END)
     else:
       res.config(text="Password length must be atleast greater than 4",fg="red")
       ent.delete(0,END)
    except:
      res.config(text="Only Numbers are allowed",fg="red")
      ent.delete(0,END)


def strong_pass():
    try:
     n=int(ent.get())
     pas=""
     if n>4:
      for i in range(n):
        pas+=random.choice(char2)
      res.config(text=f"{pas}",fg="green2")
      ent.delete(0,END)
     else:
      res.config(text="Password length must be atleast greater than 4",fg="red")
      ent.delete(0,END)
    except:
      res.config(text="Only Numbers are allowed",fg="red")
      ent.delete(0,END)
def copy_password():
    password = res.cget("text")  # label se password le rahe hain
    if password:  # agar password empty nahi hai
        root.clipboard_clear()            # clipboard ko clear karo
        root.clipboard_append(password)   # password clipboard me daalo
        root.update()                     # clipboard update karo
        status_label.config(text="✅ Password copied to clipboard!")

root=Tk()
root.title("Password generator")
root.config(bg="black")
root.geometry("700x300")
lb1=Label(root,text="Password Generator",font=("Calibri",22,"bold"),bg="green",fg="yellow")
lb1.pack(fill=X)
lb2=Label(root,text="Enter length of password : ",font=("Arial",18),bg="black",fg="chocolate")
lb2.place(x=60,y=80)
ent=Entry(root,font=("Calibri",18),width=12)
ent.place(x=50,y=140)

btn1=Button(root,text="Normal Password",font=("Calibri",17),bg="blue",fg="white",bd=2,command=normal_pass)
btn1.place(x=250,y=140)

btn2=Button(root,text="Strong Password",font=("Calibri",17),bg="blue",fg="white",bd=2,command=strong_pass)
btn2.place(x=450,y=140)




res=Label(root,text="Result... ",font=("Arial",18),bg="black",fg="blue",wraplength=350)
res.place(x=50,y=200)

Button(root, text="Copy Password", command=copy_password).place(x=50,y=250)

status_label =Label(root, text="", fg="green")
status_label.place(x=200,y=250)

root.mainloop()
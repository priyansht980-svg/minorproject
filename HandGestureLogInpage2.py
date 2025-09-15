from customtkinter import *

root = CTk()
root.title("Hand Gesture Login Page")
root.geometry("600x400+300+150")
root.resizable(False, False)

def show1():
    root.destroy()
    import HandGesturePage4

t1 = CTkLabel(root, text="HAND GESTURE LOGIN", text_color="white", corner_radius=10,font=("Calibri", 30))
l1 = CTkLabel(root, text="Username", text_color="white", font=("Calibri", 20))
l2 = CTkLabel(root, text="Password", text_color="white", font=("Calibri", 20))

t1.place(x=150, y=50)
l1.place(x=100, y=150)
l2.place(x=100, y=200)

username_entry = CTkEntry(root, width=200, height=30, font=("Calibri", 15))
password_entry = CTkEntry(root, width=200, height=30, font=("Calibri", 15), show="*")

username_entry.place(x=250, y=150)
password_entry.place(x=250, y=200)

login_btn = CTkButton(root, text="Login", text_color="black", font=("Calibri", 20),hover_color="white", border_width=1, border_color="black",width=150, height=40, corner_radius=8,command=show1)
login_btn.place(x=240, y=260)

root.mainloop()

import customtkinter as ctk

root = ctk.CTk()
root.title("Hand Gesture Verification")
root.geometry("600x400+300+150")
root.resizable(False, False)

def show1():
    root.destroy()
    import HandGestureLogInpage2


def show2():
    root.destroy()
    import HandGestureSignInPage3

l1 = ctk.CTkLabel(root, text="Create Account", text_color="white", corner_radius=10,font=("Calibri", 30))
b1 = ctk.CTkButton(root, text="Login", text_color="black", font=("Calibri", 20),hover_color="white", border_width=1, border_color="black",width=300, height=40, corner_radius=10,command=show1)
b2 = ctk.CTkButton(root, text="SignIn",text_color="black", font=("Calibri", 20),hover_color="white", border_width=1, border_color="black",width=300, height=40, corner_radius=10,command=show2)
l1.place(x=150, y=50)
b1.place(x=150, y=150)
b2.place(x=150, y=200)

root.mainloop()

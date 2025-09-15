import customtkinter as ctk

root = ctk.CTk()
root.title("Hand Gesture Verification")
root.geometry("1500x800+60+50")
root.resizable(False, False)

def show1():
    root.destroy()
    import HandGesturePage4

l1 = ctk.CTkLabel(root, text="HAND GESTURE SIGNIN",text_color="white", corner_radius=10,font=("Calibri", 30))
l2 = ctk.CTkLabel(root, text="Enter Username:",text_color="white", font=("Calibri", 20))
t1 = ctk.CTkEntry(root, width=250, font=("Cambria", 20))
l3 = ctk.CTkLabel(root, text="Enter Email:",text_color="white", font=("Calibri", 20))
t2 = ctk.CTkEntry(root, width=250, font=("Cambria", 20))
l4 = ctk.CTkLabel(root, text="Enter Phone Number:",text_color="white", font=("Calibri", 20))
t3 = ctk.CTkEntry(root, width=250, font=("Cambria", 20))
l5 = ctk.CTkLabel(root, text="Enter Password:",text_color="white", font=("Calibri", 20))
t4 = ctk.CTkEntry(root, width=250, font=("Cambria", 20), show="*")
l6 = ctk.CTkLabel(root, text="Confirm Password:",text_color="white", font=("Calibri", 20))
t5 = ctk.CTkEntry(root, width=250, font=("Cambria", 20), show="*")
b1 = ctk.CTkButton(root, text="Submit", font=("Calibri", 20),text_color="white", hover_color="white",border_width=1, border_color="black",corner_radius=10, width=300, height=40,command=show1)

l1.place(x=470, y=40)
l2.place(x=450, y=120)
t1.place(x=700, y=120)
l3.place(x=450, y=170)
t2.place(x=700, y=170)
l4.place(x=450, y=220)
t3.place(x=700, y=220)
l5.place(x=450, y=270)
t4.place(x=700, y=270)
l6.place(x=450, y=320)
t5.place(x=700, y=320)
b1.place(x=570, y=400)

root.mainloop()

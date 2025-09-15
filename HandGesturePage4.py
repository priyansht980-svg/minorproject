import customtkinter as ctk

root = ctk.CTk()
root.title("Hand Gesture Page")
root.geometry("600x400+300+150")
root.resizable(False, False)


b1 = ctk.CTkButton(root, text="Hand Get Volume", text_color="black", font=("Calibri", 20),hover_color="white", border_width=1, border_color="black",width=300, height=40, corner_radius=10)
b2 = ctk.CTkButton(root, text="Hand Get Paint",text_color="black", font=("Calibri", 20),hover_color="white", border_width=1, border_color="black",width=300, height=40, corner_radius=10)
b3 = ctk.CTkButton(root, text="Hand Get Call", text_color="black", font=("Calibri", 20),hover_color="white", border_width=1, border_color="black",width=300, height=40, corner_radius=10)

b1.place(x=150, y=100)
b2.place(x=150, y=200)
b3.place(x=150, y=300)

root.mainloop()
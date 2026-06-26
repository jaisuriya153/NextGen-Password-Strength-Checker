import customtkinter as ctk
from dashboard import Dashboard

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class Login(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("SentinelPass")
        self.geometry("1400x800")

        self.frame=ctk.CTkFrame(self,width=450,height=500,corner_radius=20)
        self.frame.place(relx=0.5,rely=0.5,anchor="center")

        ctk.CTkLabel(self.frame,text="SentinelPass",font=("Poppins",30,"bold")).pack(pady=20)

        self.user=ctk.CTkEntry(self.frame,width=300,placeholder_text="Username")
        self.user.pack(pady=10)

        self.passw=ctk.CTkEntry(self.frame,width=300,show="*",placeholder_text="Password")
        self.passw.pack(pady=10)

        ctk.CTkButton(self.frame,text="Login",width=300,height=45,command=self.login).pack(pady=20)

    def login(self):
        self.destroy()
        Dashboard().mainloop()
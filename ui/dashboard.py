import customtkinter as ctk

class Dashboard(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("SentinelPass Dashboard")
        self.geometry("1600x900")

        sidebar=ctk.CTkFrame(self,width=250)
        sidebar.pack(side="left",fill="y")

        ctk.CTkLabel(sidebar,text="SentinelPass",font=("Poppins",28,"bold")).pack(pady=30)

        menus=[
        "Dashboard",
        "Password Analyzer",
        "Pattern Detection",
        "Dynamic Programming",
        "Attack Simulation",
        "Generator",
        "Analytics",
        "Reports",
        "Settings"
        ]

        for i in menus:
            ctk.CTkButton(sidebar,text=i,width=200,height=45).pack(pady=8)

        body=ctk.CTkFrame(self)
        body.pack(expand=True,fill="both",padx=20,pady=20)

        ctk.CTkLabel(body,text="Cyber Security Dashboard",font=("Poppins",35,"bold")).pack(pady=20)

        cards=ctk.CTkFrame(body)
        cards.pack(fill="x",padx=20)

        for i in range(4):
            card=ctk.CTkFrame(cards,width=250,height=130)
            card.pack(side="left",padx=15,pady=20)

            ctk.CTkLabel(card,text=f"Card {i+1}",font=("Poppins",22,"bold")).place(relx=0.5,rely=0.4,anchor="center")
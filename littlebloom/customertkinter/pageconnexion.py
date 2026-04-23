import customtkinter as ctk

class ConnexionPage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(fg_color="white")

        # Header
        self.header = ctk.CTkFrame(self, fg_color="transparent")
        self.header.pack(pady=(40, 20))

        self.title_l = ctk.CTkLabel(self.header, text="Little", font=("Helvetica", 45, "bold"), text_color="black")
        self.title_l.grid(row=0, column=0)
        self.title_b = ctk.CTkLabel(self.header, text="Bloom", font=("Helvetica", 45, "bold"), text_color="#3b82f6")
        self.title_b.grid(row=0, column=1)

        self.subtitle = ctk.CTkLabel(self, text="Gestion intelligente de votre jardin d'enfants",
                                     font=("Helvetica", 16), text_color="gray")
        self.subtitle.pack()

        self.card = ctk.CTkFrame(self, fg_color="white", corner_radius=40,
                                 border_width=1, border_color="#E0E0E0")
        self.card.pack(pady=30, padx=100, fill="both", expand=True)

        self.email_label = ctk.CTkLabel(self.card, text="Email :", font=("Helvetica", 24), text_color="black")
        self.email_label.pack(anchor="w", padx=80, pady=(40, 5))

        self.email_entry = ctk.CTkEntry(self.card, placeholder_text="exemple@mail.com",
                                        height=55, corner_radius=30, fg_color="#E5E7EB",
                                        border_width=0, font=("Helvetica", 16))
        self.email_entry.pack(fill="x", padx=80)

        self.pass_label = ctk.CTkLabel(self.card, text="Mot de passe :", font=("Helvetica", 24), text_color="black")
        self.pass_label.pack(anchor="w", padx=80, pady=(25, 5))

        self.pass_entry = ctk.CTkEntry(self.card, placeholder_text="8 caractères", show="*",
                                       height=55, corner_radius=30, fg_color="#E5E7EB",
                                       border_width=0, font=("Helvetica", 16))
        self.pass_entry.pack(fill="x", padx=80)

        self.forgot_label = ctk.CTkLabel(self.card, text="mot de passe oublié ?",
                                         font=("Helvetica", 14), text_color="black")
        self.forgot_label.pack(anchor="e", padx=80, pady=10)

        self.login_button = ctk.CTkButton(self, text="se connecter", command=self.login_event,
                                          width=220, height=50, corner_radius=25,
                                          font=("Helvetica", 18, "bold"),
                                          fg_color="#4f86f7", hover_color="#3b71db")
        self.login_button.pack(pady=(0, 40))

    def login_event(self):
        print(f"Connexion de : {self.email_entry.get()}")
        self.controller.show_frame("DashbordPage")

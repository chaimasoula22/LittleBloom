import customtkinter as ctk


class ProfilPage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(fg_color="white")

        self.main_view = ctk.CTkFrame(self, fg_color="transparent")
        self.main_view.pack(fill="both", expand=True, padx=20)

        # HEADER
        header = ctk.CTkFrame(self.main_view, fg_color="transparent")
        header.pack(fill="x", pady=(20, 10))

        ctk.CTkLabel(header, text="Little", font=("Helvetica", 40, "bold"), text_color="black").grid(row=0, column=0, sticky="w")
        ctk.CTkLabel(header, text="Bloom", font=("Helvetica", 40, "bold"), text_color="#3b82f6").grid(row=0, column=1, sticky="w")
        header.grid_columnconfigure(2, weight=1)
        ctk.CTkLabel(header, text="01-01-2026", font=("Helvetica", 14), text_color="gray").grid(row=0, column=3, sticky="e")

        # Contenu profil
        ctk.CTkLabel(self.main_view, text="Profil Utilisateur", font=("Helvetica", 28, "bold"),
                     text_color="black").pack(pady=30)

        info_frame = ctk.CTkFrame(self.main_view, fg_color="white", corner_radius=20,
                                  border_width=1, border_color="#E0E0E0")
        info_frame.pack(fill="x", padx=40, pady=10)

        for label, value in [("Nom", "Administrateur"), ("Email", "admin@littlebloom.com"), ("Rôle", "Directeur")]:
            row = ctk.CTkFrame(info_frame, fg_color="transparent")
            row.pack(fill="x", padx=30, pady=10)
            ctk.CTkLabel(row, text=f"{label} :", font=("Helvetica", 16, "bold"), text_color="black").pack(side="left")
            ctk.CTkLabel(row, text=value, font=("Helvetica", 16), text_color="gray").pack(side="left", padx=10)

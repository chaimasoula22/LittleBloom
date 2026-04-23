import customtkinter as ctk


class EnfantPage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(fg_color="white")

        self.main_view = ctk.CTkFrame(self, fg_color="transparent")
        self.main_view.pack(fill="both", expand=True, padx=20)

        # HEADER
        self.header = ctk.CTkFrame(self.main_view, fg_color="transparent")
        self.header.pack(fill="x", pady=(20, 10))

        title_l = ctk.CTkLabel(self.header, text="Little", font=("Helvetica", 40, "bold"), text_color="black")
        title_l.grid(row=0, column=0, sticky="w")
        title_b = ctk.CTkLabel(self.header, text="Bloom", font=("Helvetica", 40, "bold"), text_color="#3b82f6")
        title_b.grid(row=0, column=1, sticky="w")
        self.header.grid_columnconfigure(2, weight=1)
        date_label = ctk.CTkLabel(self.header, text="01-01-2026", font=("Helvetica", 14), text_color="gray")
        date_label.grid(row=0, column=3, sticky="e")

        # Bouton Ajouter
        note_btn = ctk.CTkButton(self.main_view, text="+ Ajouter une note",
                                 fg_color="#3b82f6", corner_radius=20)
        note_btn.pack(anchor="ne", pady=(0, 20))

        # Profil enfant
        profile_header = ctk.CTkFrame(self.main_view, fg_color="transparent")
        profile_header.pack(fill="x", pady=10)

        name_label = ctk.CTkLabel(profile_header, text="chayma soula", font=("Helvetica", 32))
        name_label.pack(side="left", padx=(50, 20))

        # Grille de boutons d'informations
        grid_frame = ctk.CTkFrame(self.main_view, fg_color="transparent")
        grid_frame.pack(fill="both", expand=True, pady=20)
        grid_frame.grid_columnconfigure((0, 1, 2), weight=1)

        info_buttons = [
            ("informations", 0, 0), ("Date de naissance", 0, 1), ("présences", 0, 2),
            ("santé", 1, 0), ("paiement", 1, 1), ("notes de maitresse", 1, 2)
        ]

        for text, r, c in info_buttons:
            border_col = "#3b82f6" if text == "santé" else "#E0E0E0"
            btn = ctk.CTkButton(grid_frame, text=text, fg_color="white", text_color="black",
                                border_width=2, border_color=border_col, corner_radius=40,
                                height=100, hover_color="#F5F5F5", font=("Helvetica", 16))
            btn.grid(row=r, column=c, padx=10, pady=10, sticky="nsew")

        download_btn = ctk.CTkButton(self.main_view, text="télécharger fiche",
                                     fg_color="#6096ff", corner_radius=20)
        download_btn.pack(anchor="se", pady=20)

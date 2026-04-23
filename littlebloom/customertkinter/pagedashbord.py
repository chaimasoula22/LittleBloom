import customtkinter as ctk


class DashbordPage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(fg_color="white")

        # Zone principale
        self.main_view = ctk.CTkFrame(self, fg_color="transparent")
        self.main_view.pack(fill="both", expand=True, padx=20)

        # HEADER
        self.header = ctk.CTkFrame(self.main_view, fg_color="transparent")
        self.header.pack(fill="x", pady=(20, 10))

        self.title_l = ctk.CTkLabel(self.header, text="Little", font=("Helvetica", 45, "bold"), text_color="black")
        self.title_l.grid(row=0, column=0, sticky="w")
        self.title_b = ctk.CTkLabel(self.header, text="Bloom", font=("Helvetica", 45, "bold"), text_color="#3b82f6")
        self.title_b.grid(row=0, column=1, sticky="w")
        self.header.grid_columnconfigure(2, weight=1)
        self.date_label = ctk.CTkLabel(self.header, text="01-01-2026", font=("Helvetica", 14), text_color="gray")
        self.date_label.grid(row=0, column=3, sticky="e")

        # STATISTIQUES
        self.stats_frame = ctk.CTkFrame(self.main_view, fg_color="transparent")
        self.stats_frame.pack(fill="x", pady=20)

        self.create_stat_card(self.stats_frame, "Total enfants", "#82b1ff", 0)
        self.create_stat_card(self.stats_frame, "Paiements", "#69f0ae", 1)
        self.create_stat_card(self.stats_frame, "Présences", "#fff59d", 2)
        self.create_stat_card(self.stats_frame, "Enseignants", "#ffab91", 3)

        # Zone basse
        self.bottom_frame = ctk.CTkFrame(self.main_view, fg_color="transparent")
        self.bottom_frame.pack(fill="both", expand=True)

        # Carte Graphique
        self.chart_card = ctk.CTkFrame(self.bottom_frame, fg_color="white", corner_radius=40,
                                       border_width=1, border_color="#E0E0E0")
        self.chart_card.pack(side="left", fill="both", expand=True, padx=(0, 10), pady=10)

        ctk.CTkLabel(self.chart_card, text="📈 Graphique paiements mensuels",
                     font=("Helvetica", 14), text_color="black").pack(pady=10)

        self.canvas = ctk.CTkCanvas(self.chart_card, width=150, height=150, bg="white", highlightthickness=0)
        self.canvas.pack(pady=10)
        self.canvas.create_arc(10, 10, 140, 140, start=270, extent=270,
                               fill="#A3E635", outline="#A3E635", width=20, style="arc")
        self.canvas.create_arc(10, 10, 140, 140, start=180, extent=90,
                               fill="#FF6B6B", outline="#FF6B6B", width=20, style="arc")

        # Colonne de droite
        self.right_col = ctk.CTkFrame(self.bottom_frame, fg_color="transparent")
        self.right_col.pack(side="right", fill="both", expand=True)

        self.create_info_card(self.right_col, "Alertes Médicales", "Cas de grippe signalé")
        self.create_info_card(self.right_col, "Prochain événements", "15-04-2026 : Sortie parc")

    def create_stat_card(self, parent, text, color, col):
        card = ctk.CTkFrame(parent, fg_color=color, corner_radius=15, height=100)
        card.grid(row=0, column=col, padx=5, sticky="nsew")
        parent.grid_columnconfigure(col, weight=1)
        ctk.CTkLabel(card, text=text, font=("Helvetica", 14, "bold"), text_color="black").pack(pady=25)

    def create_info_card(self, parent, title, desc):
        card = ctk.CTkFrame(parent, fg_color="white", corner_radius=40,
                            border_width=1, border_color="#E0E0E0")
        card.pack(fill="x", pady=10)
        ctk.CTkLabel(card, text=title, font=("Helvetica", 14, "bold"), text_color="black").pack(pady=(15, 0))
        ctk.CTkLabel(card, text=desc, font=("Helvetica", 16), text_color="gray").pack(pady=(0, 15))

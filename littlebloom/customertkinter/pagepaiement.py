import customtkinter as ctk


class PaiementPage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(fg_color="white")

        # HEADER
        self.header = ctk.CTkFrame(self, fg_color="transparent")
        self.header.pack(fill="x", pady=(10, 20), padx=20)

        self.title_l = ctk.CTkLabel(self.header, text="Little", font=("Helvetica", 35, "bold"), text_color="black")
        self.title_l.grid(row=0, column=0, sticky="w")
        self.title_b = ctk.CTkLabel(self.header, text="Bloom", font=("Helvetica", 35, "bold"), text_color="#3b82f6")
        self.title_b.grid(row=0, column=1, sticky="w")
        self.header.grid_columnconfigure(2, weight=1)
        self.date_label = ctk.CTkLabel(self.header, text="01-01-2026", font=("Helvetica", 14), text_color="gray")
        self.date_label.grid(row=0, column=3, sticky="e")

        # Badges
        self.badge_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.badge_frame.pack(fill="x", padx=20)

        self.jan_badge = ctk.CTkLabel(self.badge_frame, text="janvier payé",
                                      fg_color="#dcfce7", text_color="black",
                                      corner_radius=20, width=150, height=45, font=("Helvetica", 14))
        self.jan_badge.pack(side="left", padx=10)

        self.feb_badge = ctk.CTkLabel(self.badge_frame, text="fevrier non payé",
                                      fg_color="#fee2e2", text_color="black",
                                      corner_radius=20, width=150, height=45, font=("Helvetica", 14))
        self.feb_badge.pack(side="left", padx=10)

        # Graphique
        self.canvas_size = 250
        self.canvas = ctk.CTkCanvas(self, width=self.canvas_size, height=self.canvas_size,
                                    bg="white", highlightthickness=0)
        self.canvas.pack(pady=40)
        coord = (20, 20, 230, 230)
        self.canvas.create_arc(coord, start=90, extent=288,
                               fill="#dcfce7", outline="#dcfce7", width=40, style="arc")
        self.canvas.create_arc(coord, start=90, extent=-72,
                               fill="#fca5a5", outline="#fca5a5", width=40, style="arc")
        self.canvas.create_text(self.canvas_size / 2, self.canvas_size / 2,
                                text="80%", font=("Helvetica", 40, "bold"), fill="black")

        self.rappel_btn = ctk.CTkButton(self, text="envoyer rappel",
                                        fg_color="red", hover_color="#cc0000",
                                        text_color="white", corner_radius=25,
                                        width=180, height=45, font=("Helvetica", 14, "bold"))
        self.rappel_btn.pack(side="bottom", anchor="se", padx=20, pady=20)

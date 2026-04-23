import customtkinter as ctk


class PresencePage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(fg_color="white")

        self.main_view = ctk.CTkFrame(self, fg_color="transparent")
        self.main_view.pack(fill="both", expand=True, padx=20)

        # HEADER
        header = ctk.CTkFrame(self.main_view, fg_color="transparent")
        header.pack(fill="x", pady=(10, 20))

        title_frame = ctk.CTkFrame(header, fg_color="transparent")
        title_frame.pack(side="left")
        ctk.CTkLabel(title_frame, text="Little", font=("Helvetica", 35, "bold"), text_color="black").grid(row=0, column=0)
        ctk.CTkLabel(title_frame, text="Bloom", font=("Helvetica", 35, "bold"), text_color="#3b82f6").grid(row=0, column=1)
        ctk.CTkLabel(header, text="01-01-2026", font=("Helvetica", 14), text_color="gray").pack(side="right")

        ctk.CTkLabel(self.main_view, text="Présences", font=("Helvetica", 30)).pack(pady=10)

        # Badges statistiques
        badge_frame = ctk.CTkFrame(self.main_view, fg_color="transparent")
        badge_frame.pack(pady=10)

        ctk.CTkLabel(badge_frame, text="23\nabsents", fg_color="#dcfce7",
                     corner_radius=30, width=180, height=90, text_color="black").grid(row=0, column=0, padx=10)
        ctk.CTkLabel(badge_frame, text="80\nen retard", fg_color="#fca5a5",
                     corner_radius=30, width=180, height=90, text_color="black").grid(row=0, column=1, padx=10)

        # Graphique à barres
        bar_canvas = ctk.CTkCanvas(self.main_view, width=500, height=250, bg="white", highlightthickness=0)
        bar_canvas.pack(pady=20)

        colors = ["#3b82f6", "#f97316", "#22c55e", "#ef4444", "#a855f7"]
        heights = [150, 80, 60, 180, 175]
        for i, h in enumerate(heights):
            bar_canvas.create_rectangle(50 + i * 90, 220 - h, 100 + i * 90, 220,
                                        fill=colors[i], outline=colors[i])

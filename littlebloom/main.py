import customtkinter as ctk
from customertkinter.pagedashbord import DashbordPage
from customertkinter.pageenfant import EnfantPage
from customertkinter.pageprofil import ProfilPage
from customertkinter.pagepaiement import PaiementPage
from customertkinter.pagepresence import PresencePage
from customertkinter.pageconnexion import ConnexionPage
class MainApplication(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("LittleBloom - Système de Gestion Scolaire")
        self.geometry("1200x800")
        self.configure(fg_color="white")

        # Sidebar
        self.sidebar = ctk.CTkFrame(self, fg_color="#E0E0E0", corner_radius=50, width=220)
        self.sidebar.pack(side="left", fill="y", padx=20, pady=20)
        self.sidebar.pack_propagate(False)

        # Container Central
        self.container = ctk.CTkFrame(self, fg_color="transparent")
        self.container.pack(side="right", fill="both", expand=True, padx=10, pady=10)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        # Initialisation des Pages
        self.frames = {}

        all_pages = (
            DashbordPage, EnfantPage, ProfilPage,
            PaiementPage, PresencePage, ConnexionPage
        )

        for F in all_pages:
            page_name = F.__name__
            frame = F(parent=self.container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        # Créer le menu et afficher la page initiale APRÈS la boucle
        self.create_sidebar_menu()
        self.show_frame("ConnexionPage")

    def create_sidebar_menu(self):
        logo_label = ctk.CTkLabel(self.sidebar, text="Menu", font=("Helvetica", 20, "bold"), text_color="black")
        logo_label.pack(pady=(30, 20))

        menu_data = [
            ("Dashboard", "DashbordPage"),
            ("Enfants", "EnfantPage"),
            ("Classes", None),
            ("Paiements", "PaiementPage"),
            ("Présences", "PresencePage"),
            ("Paramètres", None)
        ]

        for text, page_name in menu_data:
            state = "normal" if page_name else "disabled"
            btn = ctk.CTkButton(
                self.sidebar,
                text=text,
                fg_color="transparent",
                text_color="black",
                hover_color="#D0D0D0",
                font=("Helvetica", 16),
                anchor="w",
                state=state,
                command=lambda p=page_name: self.show_frame(p)
            )
            btn.pack(pady=10, padx=20, fill="x")

        logout_btn = ctk.CTkButton(
            self.sidebar,
            text="Déconnexion",
            fg_color="transparent",
            text_color="red",
            command=lambda: self.show_frame("ConnexionPage")
        )
        logout_btn.pack(side="bottom", pady=30)

    def show_frame(self, page_name):
        if page_name in self.frames:
            self.frames[page_name].tkraise()
        else:
            print(f"Erreur : La page {page_name} n'existe pas.")


if __name__ == "__main__":
    app = MainApplication()
    app.mainloop()

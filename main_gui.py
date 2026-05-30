import customtkinter as ctk
from src.interfaces.gui.janela_principal import janela_principal

def main():
    # Configurações globais de aparência
    ctk.set_appearance_mode("system")
    ctk.set_default_color_theme("blue")

    app = janela_principal()
    app.mainloop()

if __name__ == "__main__":
    main()
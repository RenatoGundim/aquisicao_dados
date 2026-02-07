import customtkinter as ctk

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")

class principal(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Configuração da janela principal
        self.title("Aplicativo de busca de metadados do Youtube")
        self.configure(bg="#2b2b2b")
        self.grid_columnconfigure(0, weight=1)

        # Elementos da interface
        # Label de boas-vindas
        self.label = ctk.CTkLabel(
                                  self,
                                  text="Bem-vindo ao aplicativo de busca de metadados do Youtube! O que deseja fazer",
                                  fg_color="#3c3f41",
                                  text_color="#ffffff",
                                  wraplength=350, # Largura máxima do texto em pixels antes de quebrar para a próxima linha
                                  justify="center" # Alinhamento do texto
                                  )
        self.label.grid(row=0, column=0)

        # Frame para as opções de rádio
        self.frame_opcoes = ctk.CTkFrame(self)
        self.frame_opcoes.grid(row=1, column=0, pady=10)

        # Opções de rádio para as funcionalidades
        self.radio_var = ctk.StringVar(value="1")
        self.radio1 = ctk.CTkRadioButton(self.frame_opcoes, text="Buscar metadados em um canal e salvá-los", variable=self.radio_var, value="1")
        self.radio1.grid(row=0, column=0, sticky="w", pady=5, padx=5)
        self.radio2 = ctk.CTkRadioButton(self.frame_opcoes, text="Exibir metadados salvos de um canal", variable=self.radio_var, value="2")
        self.radio2.grid(row=1, column=0, sticky="w", pady=5, padx=5)
        self.radio3 = ctk.CTkRadioButton(self.frame_opcoes, text="Adicionar um canal", variable=self.radio_var, value="3")
        self.radio3.grid(row=2, column=0, sticky="w", pady=5, padx=5)

        # Frame para os botões
        self.frame_botoes = ctk.CTkFrame(self)
        self.frame_botoes.grid(row=4, column=0, pady=10)

        # Botão para confirmar a escolha
        self.botao_avacar = ctk.CTkButton(self.frame_botoes, text="Avançar", command=self.on_button_click, fg_color="#3c3f41", text_color="#ffffff")
        self.botao_avacar.grid(row=0, column=0, padx=5)
        self.botao_sair = ctk.CTkButton(self.frame_botoes, text="Sair", command=self.destroy, fg_color="#3c3f41", text_color="#ffffff")
        self.botao_sair.grid(row=0, column=1, padx=5)

    def on_button_click(self):
        self.label.configure(text="Botão Clicado!")

if __name__ == "__main__":
    app = principal()
    app.mainloop()
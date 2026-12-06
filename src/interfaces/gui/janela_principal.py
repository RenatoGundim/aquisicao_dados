import customtkinter as ctk, CTkMessagebox as ctkm
from .janela_selecao_canais import janela_selecao_canais
from .cadastrar_canal import cadastrar_canal

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")

class janela_principal(ctk.CTk):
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
                                  text="Bem-vindo ao aplicativo de busca de metadados do Youtube! O que deseja fazer?",
                                  text_color="white",
                                  wraplength=350, # Largura máxima do texto em pixels antes de quebrar para a próxima linha
                                  justify="center" # Alinhamento do texto
                                  )
        self.label.grid(row=0, column=0, padx=10, pady=10)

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

        # Inicializar janelas de seleção de canais e cadastro de canal
        self.janela_selecao_canais = None
        self.janela_cadastro_canal = None

        # Frame para os botões
        self.frame_botoes = ctk.CTkFrame(self)
        self.frame_botoes.grid(row=4, column=0, pady=10)

        # Botão para confirmar a escolha
        self.botao_avancar = ctk.CTkButton(self.frame_botoes, text="Avançar", command=self.on_avancar_click, fg_color="#3c3f41", text_color="#ffffff")
        self.botao_avancar.grid(row=0, column=0, padx=5)
        self.botao_sair = ctk.CTkButton(self.frame_botoes, text="Sair", command=self.on_sair_click, fg_color="#3c3f41", text_color="#ffffff")
        self.botao_sair.grid(row=0, column=1, padx=5)

    def on_avancar_click(self):
        if self.radio_var.get() == "1":
            if self.janela_selecao_canais is None or not self.janela_selecao_canais.winfo_exists():
                self.janela_selecao_canais = janela_selecao_canais(self)
            else:
                self.janela_selecao_canais.focus()  # Traz a janela para o topo

        elif self.radio_var.get() == "3":
            if self.janela_cadastro_canal is None or not self.janela_cadastro_canal.winfo_exists():
                self.janela_cadastro_canal = cadastrar_canal(self)
            else:
                self.janela_cadastro_canal.focus()  # Traz a janela para o topo

    def on_sair_click(self):
        dialogo = ctkm.CTkMessagebox(
            title="Confirmação",
            message="Tem certeza de que deseja sair?",
            icon="question",
            option_1="Sim",
            option_2="Não"
        )
        if dialogo.get() == "Sim":
            self.destroy()

if __name__ == "__main__":
    app = janela_principal()
    app.mainloop()
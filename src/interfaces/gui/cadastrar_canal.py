import customtkinter as ctk
import CTkMessagebox as ctkm
from src.core.Canal import Canal


class cadastrar_canal(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        # Configuração da janela de cadastro de canal
        self.title("Cadastrar Canal")

        # Limite de tamanho para os campos de entrada
        def validar_tamanho_id(texto):
            return len(texto) <= 24
        def validar_tamanho_nome(texto):
            return len(texto) <= 100

        # Registra a função de validar tamanho
        validacao_id = parent.register(validar_tamanho_id)
        validacao_nome = parent.register(validar_tamanho_nome)

        # Elementos da interface

        # ID do canal
        self.label_id = ctk.CTkLabel(self, text="ID:")
        self.label_id.grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.entry_id = ctk.CTkEntry(self, width=300, validate="key", validatecommand=(validacao_id, "%P"))
        self.entry_id.grid(row=0, column=1, padx=10, pady=5, sticky="w")

        # Nome do canal
        self.label_nome = ctk.CTkLabel(self, text="Nome:")
        self.label_nome.grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.entry_nome = ctk.CTkEntry(self, width=300, validate="key", validatecommand=(validacao_nome, "%P"))
        self.entry_nome.grid(row=1, column=1, padx=10, pady=5, sticky="w")

        # Botão para cadastrar o canal
        self.btn_cadastrar = ctk.CTkButton(self, text="Cadastrar", state="disabled", command=self.cadastrar_canal)
        self.btn_cadastrar.grid(row=2, column=0, padx=10, pady=10)

        # Botão para limpar os campos
        self.btn_limpar = ctk.CTkButton(self, text="Limpar", state="disabled", command=self.limpar_campos)
        self.btn_limpar.grid(row=2, column=1, padx=10, pady=10)

        self.entry_id.bind("<KeyRelease>", lambda _event: self.verificar_campos())
        self.entry_nome.bind("<KeyRelease>", lambda _event: self.verificar_campos())

    def verificar_campos(self):
        id_canal = self.entry_id.get().strip()
        nome_canal = self.entry_nome.get().strip()
        campos_preenchidos = bool(id_canal or nome_canal)

        self.btn_cadastrar.configure(state="normal" if id_canal and nome_canal else "disabled")
        self.btn_limpar.configure(state="normal" if campos_preenchidos else "disabled")

    def limpar_campos(self):
        """Limpa os campos de entrada."""
        self.entry_id.delete(0, ctk.END)
        self.entry_nome.delete(0, ctk.END)
        self.verificar_campos()

    def cadastrar_canal(self):
        id_canal = self.entry_id.get().strip()
        nome_canal = self.entry_nome.get().strip()
        if not id_canal or not nome_canal:
            ctkm.CTkMessagebox(
                title="Erro",
                message="Por favor, preencha todos os campos.",
                icon="cancel",
                option_1="OK",
            )
            return

        canal = Canal()
        canal.adicionar(id_canal, nome_canal)
        self.limpar_campos()
        parent = self.parent
        if hasattr(parent, 'atualiza_lista'):
            parent.atualiza_lista()
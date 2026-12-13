import customtkinter as ctk
from src.core.Canal import Canal
import CTkMessagebox as ctkm

class editar_canal(ctk.CTkToplevel):
    def __init__(self, parent, canal_id, canal_nome):
        super().__init__(parent)
        self.parent = parent
        self.canal_id = canal_id
        self.canal_nome = canal_nome
        self.canal = Canal()

        # Configuração da janela de edição de canal
        self.title("Editar Canal")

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
        self.entry_id.insert(0, canal_id)

        # Nome do canal
        self.label_nome = ctk.CTkLabel(self, text="Nome:")
        self.label_nome.grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.entry_nome = ctk.CTkEntry(self, width=300, validate="key", validatecommand=(validacao_nome, "%P"))
        self.entry_nome.grid(row=1, column=1, padx=10, pady=5, sticky="w")
        self.entry_nome.insert(0, canal_nome)

        # Botão para salvar as alterações
        self.btn_salvar = ctk.CTkButton(self, text="Salvar", state="disabled", command=self.salvar_alteracoes)
        self.btn_salvar.grid(row=2, column=0, padx=10, pady=10)
        self.btn_cancelar = ctk.CTkButton(self, text="Cancelar", state="disabled", command=self.destroy)
        self.btn_cancelar.grid(row=2, column=1, padx=10, pady=10)

        self.entry_id.bind("<KeyRelease>", lambda _event: self.verificar_campos())
        self.entry_nome.bind("<KeyRelease>", lambda _event: self.verificar_campos())

    def salvar_alteracoes(self):
        """Salva as alterações feitas no canal"""
        novo_id = self.entry_id.get().strip()
        novo_nome = self.entry_nome.get().strip()

        if not novo_id or not novo_nome:
            ctkm.CTkMessagebox(title="Erro", message="ID e Nome não podem estar vazios.", icon="cancel", option_1="OK")
            return
        if novo_id == self.canal_id and novo_nome == self.canal_nome:
            ctkm.CTkMessagebox(title="Erro", message="É necessário alterar o ID ou o Nome.", icon="cancel", option_1="OK")
            return

        # Atualiza o canal no banco de dados
        self.canal.atualizar(self.canal_id, novo_id, novo_nome)
        ctkm.CTkMessagebox(title="Sucesso", message="Canal atualizado com sucesso!", icon="check")
        self.parent.atualiza_lista()
        self.destroy()  # Fecha a janela de edição

    def verificar_campos(self):
        id_canal = self.entry_id.get().strip()
        nome_canal = self.entry_nome.get().strip()
        campos_preenchidos = bool(id_canal or nome_canal)

        self.btn_salvar.configure(state="normal" if id_canal and nome_canal else "disabled")
        self.btn_cancelar.configure(state="normal" if campos_preenchidos else "disabled")
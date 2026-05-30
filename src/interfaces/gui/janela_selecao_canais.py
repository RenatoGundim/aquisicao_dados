import customtkinter as ctk
from src.core.Canal import Canal

class janela_selecao_canais(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.selected_channel = None
        self.canal = Canal()

        # Configuração da janela de seleção de canais
        self.title("Seleção de Canais")
        
        # Configurar o grid para expandir corretamente
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Elementos da interface
        self.label = ctk.CTkLabel(self, text="Selecione um canal:")
        self.label.grid(row=0, column=0, columnspan=3, padx=10, pady=10)

        # Criando um frame rolável que armazenará a lista de canais
        self.frame_lista = ctk.CTkScrollableFrame(self, width=300, height=200)        
        self.frame_lista.grid(row=1, column=0, columnspan=3, padx=10, pady=10, sticky="nsew")

        self.atualiza_lista()

        # Botões para cadastar, atualizar a lista, e excluir canais
        self.btn_cadastrar = ctk.CTkButton(self, text="Cadastrar Canal", command=self.cadastrar_canal)
        self.btn_cadastrar.grid(row=2, column=0, padx=5, pady=10, sticky="ew")

        self.btn_atualizar = ctk.CTkButton(self, text="Atualizar Lista", command=self.atualiza_lista)
        self.btn_atualizar.grid(row=2, column=1, padx=5, pady=10, sticky="ew")

        self.btn_excluir = ctk.CTkButton(self, text="Excluir Canal", command=self.excluir_canal)
        self.btn_excluir.grid(row=2, column=2, padx=5, pady=10, sticky="ew")
    
    def atualiza_lista(self):
        # Limpar o frame antes de atualizar a lista
        for widget in self.frame_lista.winfo_children():
            widget.destroy()

        # Obter a lista de canais do banco de dados
        canais = self.canal.buscar_todos()   
        for canal in canais:
            canal_id, canal_nome = canal
            btn_canal = ctk.CTkButton(self.frame_lista, text=canal_nome, command=lambda c=canal: self.selecionar_canal(c))
            btn_canal.pack(pady=5)



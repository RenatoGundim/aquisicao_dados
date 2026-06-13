import customtkinter as ctk
from src.core.Canal import Canal
from .cadastrar_canal import cadastrar_canal

class janela_selecao_canais(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.selected_channel = None
        self.canal = Canal()

        # Configuração da janela de seleção de canais
        self.title("Seleção de Canais")
        self.geometry("400x400")
        self.minsize(300, 300)
        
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
        """Atualiza a lista de canais do banco de dados"""
        try:
            # Limpar o frame antes de atualizar a lista
            for widget in self.frame_lista.winfo_children():
                widget.destroy()

            # Obter a lista de canais do banco de dados
            canais = self.canal.buscar_todos()
            
            if not canais:
                label_vazio = ctk.CTkLabel(self.frame_lista, text="Nenhum canal cadastrado.", text_color="gray")
                label_vazio.pack(pady=20)
                return
            
            for canal in canais:
                canal_id, canal_nome = canal
                btn_canal = ctk.CTkButton(
                    self.frame_lista, 
                    text=canal_nome, 
                    command=lambda c=canal: self.selecionar_canal(c)
                )
                btn_canal.pack(pady=5, fill="x", padx=5)
        except Exception as e:
            print(f"Erro ao atualizar lista: {e}")
            label_erro = ctk.CTkLabel(self.frame_lista, text=f"Erro ao carregar canais: {e}", text_color="red")
            label_erro.pack(pady=20)

    def selecionar_canal(self, canal):
        """Seleciona um canal e processa a ação"""
        self.selected_channel = canal
        print(f"Canal selecionado: {canal[1]} (ID: {canal[0]})")
        # Aqui você pode adicionar lógica para buscar metadados, exibir dados, etc.

    # Função para abrir a janela de cadastro de canal
    def cadastrar_canal(self):
        """Abre a janela de cadastro de canal"""
        janela_cadastro = cadastrar_canal(self)
        janela_cadastro.grab_set()  # Garante que a janela de cadastro seja modal   
    

    def excluir_canal(self):
        """Exclui um canal selecionado"""
        if self.selected_channel:
            print(f"Função excluir_canal não implementada ainda para {self.selected_channel[1]}")
            # TODO: Implementar exclusão de canal
        else:
            print("Selecione um canal para excluir")



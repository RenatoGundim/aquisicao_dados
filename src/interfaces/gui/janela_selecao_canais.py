import customtkinter as ctk
from src.core.Canal import Canal
from .cadastrar_canal import cadastrar_canal
from .editar_canal import editar_canal
import CTkMessagebox as ctkm

class janela_selecao_canais(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.selected_channel = None
        self.canal = Canal()

        # Configuração da janela de seleção de canais
        self.title("Seleção de Canais")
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
        self.btn_editar = ctk.CTkButton(self, text="Editar", command=self.editar_canal)
        self.btn_editar.grid(row=2, column=1, padx=5, pady=10, sticky="ew")
        self.btn_excluir = ctk.CTkButton(self, text="Excluir Canal", command=self.excluir_canal)
        self.btn_excluir.grid(row=2, column=2, padx=5, pady=10, sticky="ew")
        self.btn_excluirTodos = ctk.CTkButton(self, text="Excluir Todos", command=self.excluir_todos_canais)
        self.btn_excluirTodos.grid(row=2, column=3, columnspan=3, padx=5, pady=10, sticky="ew")


    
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

    def editar_canal(self):
        """Abre a janela de edição de canal"""
        if self.selected_channel is None:
            ctkm.CTkMessagebox(
                title="Erro",
                message="Selecione um canal antes de editar.",
                icon="cancel",
                option_1="OK",
            )
            return

        canal_id, canal_nome = self.selected_channel
        janela_edicao = editar_canal(self, canal_id, canal_nome)
        janela_edicao.grab_set()  # Garante que a janela de edição seja modal
       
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
            canal_id, canal_nome = self.selected_channel
            confirmacao = ctkm.CTkMessagebox(
                title="Confirmação",
                message=f"Tem certeza de que deseja excluir o canal '{canal_nome}'?",
                icon="question",
                option_1="Sim",
                option_2="Não"
            )
            if confirmacao.get() == "Sim":
                self.canal.excluir(canal_id)
                self.atualiza_lista()
        else:
            print("Selecione um canal para excluir")

    def excluir_todos_canais(self):
        """Exclui todos os canais cadastrados"""
        confirmacao = ctkm.CTkMessagebox(
            title="Confirmação",
            message="Tem certeza de que deseja excluir todos os canais?",
            icon="question",
            option_1="Sim",
            option_2="Não"
        )
        if confirmacao.get() == "Sim":
            self.canal.excluir_todos()
            self.atualiza_lista()



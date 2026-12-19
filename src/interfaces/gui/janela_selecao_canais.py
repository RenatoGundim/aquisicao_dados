import customtkinter as ctk
from src.core.Canal import Canal
from .cadastrar_canal import cadastrar_canal
from .editar_canal import editar_canal
import CTkMessagebox as ctkm
import CTkTable as ctkt
import tkinter as ttk

class janela_selecao_canais(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.selected_channel = None

        # Configuração da janela de seleção de canais
        self.title("Seleção de Canais")
        self.minsize(300, 300)
        
        # Configurar o grid para expandir corretamente
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Colunas que serão exibidas
        tabela = ttk.Treeview(
            self.parent,
            coluns=("id", "nome"),
            show="heading"
        )

        # Configuração dos cabeçalhos
        tabela.heading("id", text="ID")
        tabela.heading("nome", text="Nome")

        # Exibição da tabela
        tabela.grid(row=1, column=0, expand=True, padx=10, pady=10)

        self.atualiza_lista(tabela)

        # Botões para cadastar, atualizar a lista, e excluir canais
        self.btn_cadastrar = ctk.CTkButton(self, text="Cadastrar Canal", command=self.cadastrar_canal)
        self.btn_cadastrar.grid(row=2, column=0, padx=5, pady=10, sticky="ew")
        self.btn_editar = ctk.CTkButton(self, text="Editar", command=self.editar_canal)
        self.btn_editar.grid(row=2, column=1, padx=5, pady=10, sticky="ew")
        self.btn_excluir = ctk.CTkButton(self, text="Excluir Canal", command=self.excluir_canal)
        self.btn_excluir.grid(row=2, column=2, padx=5, pady=10, sticky="ew")
        self.btn_excluirTodos = ctk.CTkButton(self, text="Excluir Todos", command=self.excluir_todos_canais)
        self.btn_excluirTodos.grid(row=2, column=3, columnspan=3, padx=5, pady=10, sticky="ew")


    
    def atualiza_lista(self, tabela):
        """Atualiza a lista de canais do banco de dados"""
        canal = Canal()
        resultado = canal.buscar_todos()
        if resultado is None:
            return
        colunas, registros = resultado

        # Configura as colunas
        tabela["columns"] = colunas
        for coluna in colunas:
            tabela.heading(
                coluna,
                text=coluna.capitalize()
            )
            tabela.column(
                coluna,
                width=130,
                anchor="center"
            )

        # Limpa registros anteriores
        tabela.delete(*tabela.get_children())

        # Insere os registros
        for registro in registros:
            tabela.insert(
                "",
                "end",
                values=registro
            )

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
        """Restaura a cor de fundo padrão do item ateriormente selecionado"""
        if self.selected_channel is not None:
            for widget in self.frame_lista.winfo_children():
                if isinstance(widget, ctk.CTkButton) and widget.cget("text") == self.selected_channel[1]:
                    widget.configure(fg_color="#3c3f41")  # Cor padrão do botão
                    break

        # Destaca o canal selecionado
        for widget in self.frame_lista.winfo_children():
            if isinstance(widget, ctk.CTkButton) and widget.cget("text") == canal[1]:
                widget.configure(fg_color="#0078D7")  # Cor de destaque para o botão selecionado
                break   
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



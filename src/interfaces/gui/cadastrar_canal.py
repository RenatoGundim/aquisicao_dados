import customtkinter as ctk


class cadastrar_canal(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        # Configuração da janela de cadastro de canal
        self.title("Cadastrar Canal")
        self.geometry("400x200")
        self.minsize(300, 150)

        # Elementos da interface
        self.label = ctk.CTkLabel(self, text="Digite o nome do canal:")
        self.label.pack(pady=10)

        self.entry_nome_canal = ctk.CTkEntry(self, width=300)
        self.entry_nome_canal.pack(pady=10)

        self.btn_cadastrar = ctk.CTkButton(self, text="Pesquisar e Cadastrar", command=self.cadastrar_canal)
        self.btn_cadastrar.pack(pady=10)

    
    @staticmethod
    def pesquisar_canal(nome_do_canal, api_key):
        import requests

        url = "https://www.googleapis.com/youtube/v3/search"

        # Definindo os parâmetros da paginação e filtros
        params = {
            "part": "snippet",
            "q": nome_do_canal,
            "type": "channel",
            "maxResults": 5,  # Limita aos 5 primeiros resultados
            "key": api_key,
        }

        # Fazendo a requisição HTTP GET
        response = requests.get(url, params=params)

        if response.status_code == 200:
            dados = response.json()
            return dados.get("items", [])
        else:
            print(f"Erro na API: {response.status_code}")
            return None
import psycopg2
from .jsonStorage import jsonStorage
from datetime import datetime
import os
from dotenv import load_dotenv

# Carrega variáveis de ambiente do arquivo .env
load_dotenv()

class aquisicao_dados:
    """
        Classe para gerenciar a conexão com o banco de dados e realizar operações de inserção de dados.

        Atributos:
        host (str): Endereço do host do banco de dados.
        database (str): Nome do banco de dados.
        user (str): Usuário do banco de dados.
        password (str): Senha do usuário do banco de dados.
        conn (psycopg2.connection): Conexão com o banco de dados.
        cursor (psycopg2.cursor): Cursor para executar comandos SQL.
        json (jsonStorage): Instância da classe jsonStorage para manipulação de arquivos JSON.

        Metodos:
        conectar(): Estabelece a conexão com o banco de dados.
        desconectar(): Fecha a conexão com o banco de dados.
        criarTabelas(): Cria as tabelas necessárias no banco de dados.
        inserirDados(nome_arquivo): Insere ou atualiza os dados dos vídeos no banco de dados a partir de um arquivo JSON.
    """

    # Método construtor
    def __init__(self, id_canal):
        self.host = os.getenv('POSTGRES_HOST')
        self.database = os.getenv('POSTGRES_NAME')
        self.user = os.getenv('POSTGRES_USER')
        self.password = os.getenv('POSTGRES_PASSWORD')
        self.port = os.getenv('POSTGRES_PORT', '5432')
        self.conn = None
        self.cursor = None
        self.json = jsonStorage()
        self.id_canal = id_canal
        
        # Validar variáveis de ambiente
        if not all([self.host, self.database, self.user, self.password]):
            print("⚠️  AVISO: Variáveis de ambiente não configuradas!")
            print("   Crie um arquivo .env na raiz do projeto com as variáveis:")
            print("   - POSTGRES_HOST")
            print("   - POSTGRES_NAME")
            print("   - POSTGRES_USER")
            print("   - POSTGRES_PASSWORD")
            print("   Você pode usar .env.example como referência.")


    def conectar(self):
        """
            Estabelece a conexão com o banco de dados.

            Parâmetros:
            Nenhum.

            Retorno:
            Nenhum.
        """
        try:
            if not all([self.host, self.database, self.user, self.password]):
                raise Exception("Variáveis de ambiente não configuradas. Crie um arquivo .env com as credenciais do banco de dados.")
            
            self.conn = psycopg2.connect(
                host=self.host,
                port=self.port,
                database=self.database,
                user=self.user,
                password=self.password
            )
            print("✅ Conexão bem-sucedida ao banco de dados.")
        except Exception as e:
            print(f"❌ Erro ao conectar ao banco de dados: {e}")

    def desconectar(self):
        """
            Fecha a conexão com o banco de dados.

            Parâmetros:
            Nenhum.

            Retorno:
            Nenhum.
        """
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()


    def criarTabelas(self):
        """
            Cria as tabelas necessárias no banco de dados, caso elas não exitam.

            Parâmetros:
            Nenhum.

            Retorno:
            Nenhum.
        """
        self.cursor = self.conn.cursor()

        # Verifica se as tabelas já existem
        tables_to_check = ['video', 'canal']
        for table in tables_to_check:
            self.cursor.execute("""
                SELECT EXISTS (
                    SELECT 1 
                    FROM information_schema.tables
                    WHERE table_name = %s
                );
        """, (table,))
        exists = self.cursor.fetchone()[0]

        # Se as tabelas não existem, cria-as
        if not exists:
            try:
                self.cursor.execute(
                    f"CREATE TABLE video (ID CHAR(11) PRIMARY KEY,"
                                                                "titulo VARCHAR(100) NOT NULL,"
                                                                "descricao VARCHAR(5000) NULL,"
                                                                "data_hora_publicacao TIMESTAMPTZ NOT NULL,"
                                                                "link TEXT NOT NULL,"
                                                                "ID_CANAL CHAR(24) NOT NULL,"
                                                                "numero_visualizacoes INTEGER NOT NULL,"
                                                                "numero_likes INTEGER NOT NULL,"
                                                                "numero_favoritacoes INTEGER NOT NULL)"
                )
                self.cursor.execute(
                    f"CREATE TABLE canal (ID CHAR(24) PRIMARY KEY,"
                                                        "nome VARCHAR(100) NOT NULL)"
                )
                self.cursor.execute(f"ALTER TABLE video ADD CONSTRAINT fk_canal_video FOREIGN KEY (ID_canal) REFERENCES canal (ID)") 
                self.conn.commit()
            except psycopg2.Error as e:
                print(f"Erro ao criar a tabela: {e}")
    

    def inserirDados(self, nome_arquivo):
        """
            Insere ou atualiza os dados dos vídeos no banco de dados a partir de um arquivo JSON.

            Parâmetros:
            nome_arquivo (str): Nome do arquivo JSON a ser lido.

            Retorno:
            Nenhum.
        """
        try:
            metadados = self.json.ler(nome_arquivo)
            self.cursor = self.conn.cursor()
            for video in metadados:
                # Verifica se o vídeo já existe
                self.cursor.execute("SELECT ID FROM video WHERE ID=%s", (video['id_video'],))
                existe = self.cursor.fetchone() is not None
                if existe:
                    self.cursor.execute(
                        """
                        UPDATE video SET
                            titulo = %s,
                            descricao = %s,
                            data_hora_publicacao = %s,
                            link = %s,
                            ID_canal = %s,
                            numero_visualizacoes = %s,
                            numero_likes = %s,
                            numero_favoritacoes = %s
                        WHERE ID = %s
                        """,
                        (
                            video['titulo'],
                            video['descricao'],
                            video['data_publicacao'],
                            video['link'],
                            video['id_canal'],
                            int([it['value'] for it in video['reactions'] if it['type'] == 'viewCount'][0]), # Número de visualizações
                            int([it['value'] for it in video['reactions'] if it['type'] == 'likeCount'][0]), # Número de likes
                            int([it['value'] for it in video['reactions'] if it['type'] == 'favoriteCount'][0]), # Número de favoritacoes
                            video['id_video']  # ID do vídeo para o UPDATE
                        )
                    )
                else:
                    self.cursor.execute(
                        """
                        INSERT INTO video (
                            ID,
                            titulo,
                            descricao,
                            data_hora_publicacao,
                            link,
                            ID_canal,
                            numero_visualizacoes,
                            numero_likes,
                            numero_favoritacoes
                        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                        """,
                        (
                            video['id_video'],
                            video['titulo'],
                            video['descricao'],
                            video['data_publicacao'],
                            video['link'],
                            video['id_canal'],
                            int([it['value'] for it in video['reactions'] if it['type'] == 'viewCount'][0]), # Número de visualizações
                            int([it['value'] for it in video['reactions'] if it['type'] == 'likeCount'][0]), # Número de likes
                            int([it['value'] for it in video['reactions'] if it['type'] == 'favoriteCount'][0]) # Número de favoritacoes
                        )
                    )
                self.conn.commit()
            print("Dados inseridos ou atualizados.")
        except psycopg2.Error as e:
            print(f"Erro ao inserir dados: {e}")                
from .aquisicao_dados import aquisicao_dados

class Canal:
    """
        Classe para representar um canal do YouTube.

        Atributos:
        id (str): ID do canal do YouTube.
        nome (str): Nome do canal do YouTube.
    """

    # Método construtor
    def __init__(self):
        self.id = None
        self.nome = None
        self.descricao = None
        self.data_criacao = None
        self.pais = None
        self.numero_inscritos = None
        self.visualizacoes_totais = None
        self.numero_videos = None

    
    def adicionar(self, metadados):
        """
            Adiciona o canal ao banco de dados.

            Parâmetros:
            Nenhum.

            Retorno:
            Nenhum.
        """
        self.id = metadados.get("id_canal")
        self.nome = metadados.get("titulo")
        bd = aquisicao_dados(self.id)
        bd.conectar()
        cursor = bd.conn.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO canal (id, nome, descricao, data_criacao, pais, numero_inscritos, visualizacoes_totais, numero_videos)
                VALUES (%s, %s , %s, %s, %s, %s, %s, %s)
                ON CONFLICT (id) DO NOTHING;
                """,
                (self.id, self.nome, self.descricao, self.data_criacao, self.pais, self.numero_inscritos, self.visualizacoes_totais, self.numero_videos)
            )
            bd.conn.commit()
            print(f"Canal '{self.nome}' adicionado ao banco de dados.")
        except Exception as e:
            print(f"Erro ao adicionar canal ao banco de dados: {e}")
        finally:
            cursor.close()
            bd.desconectar( )

    def buscar_todos(self):
        """
            Busca todos os canais no banco de dados.

            Parâmetros:
            Nenhum.

            Retorno:
            Lista de tuplas: cada tupla contém o ID e o nome de um canal.
        """
        bd = aquisicao_dados(None)
        bd.conectar()
        cursor = bd.conn.cursor()
        try:
            cursor.execute("SELECT * FROM canal;")
            canais = cursor.fetchall()
            return canais
        except Exception as e:
            print(f"Erro ao buscar canais no banco de dados: {e}")
            return []
        finally:
            cursor.close()
            bd.desconectar()
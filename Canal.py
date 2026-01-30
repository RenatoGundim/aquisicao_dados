from aquisicao_dados import aquisicao_dados

class Canal:
    """
        Classe para representar um canal do YouTube.

        Parâmetros:
        id_canal (str): ID do canal do YouTube.
    """

    # Método construtor
    def __init__(self, id, nome):
        self.id = id
        self.nome = nome
    
    def adicionar(self):
        """
            Adiciona o canal ao banco de dados.

            Parâmetros:
            Nenhum.

            Retorno:
            Nenhum.
        """
        bd = aquisicao_dados(id)
        bd.conectar()
        cursor = bd.conn.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO canal (id, nome)
                VALUES (%s, %s)
                ON CONFLICT (id) DO NOTHING;
                """,
                (self.id, self.nome)
            )
            bd.conn.commit()
            print(f"Canal '{self.nome}' adicionado ao banco de dados.")
        except Exception as e:
            print(f"Erro ao adicionar canal ao banco de dados: {e}")
        finally:
            cursor.close()
            bd.desconectar( )
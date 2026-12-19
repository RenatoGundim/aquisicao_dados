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


    def adicionar(self, id, nome):
        """
            Adiciona o canal ao banco de dados.

            Parâmetros:
            Nenhum.

            Retorno:
            Nenhum.
        """

        self.id = id
        self.nome = nome

        bd = aquisicao_dados(self.id)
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
            bd.desconectar()

    def atualizar(self, id_antigo, novo_id, novo_nome):
        """
            Atualiza o canal no banco de dados.

            Parâmetros:
            id_antigo (str): ID antigo do canal.
            novo_id (str): Novo ID do canal.
            novo_nome (str): Novo nome do canal.

            Retorno:
            Nenhum.
        """
        bd = aquisicao_dados(id_antigo)
        bd.conectar()
        cursor = bd.conn.cursor()
        try:
            cursor.execute(
                """
                UPDATE canal
                SET id = %s, nome = %s
                WHERE id = %s;
                """,
                (novo_id, novo_nome, id_antigo)
            )
            bd.conn.commit()
            print(f"Canal com ID '{id_antigo}' atualizado para ID '{novo_id}' e nome '{novo_nome}'.")
        except Exception as e:
            print(f"Erro ao atualizar canal no banco de dados: {e}")
        finally:
            cursor.close()
            bd.desconectar()

    def excluir(self, id):
        """
            Exclui o canal do banco de dados.

            Parâmetros:
            id (str): ID do canal a ser excluído.

            Retorno:
            Nenhum.
        """
        bd = aquisicao_dados(id)
        bd.conectar()
        cursor = bd.conn.cursor()
        try:
            cursor.execute("DELETE FROM canal WHERE id = %s;", (id,))
            bd.conn.commit()
            print(f"Canal com ID '{id}' excluído do banco de dados.")
        except Exception as e:
            print(f"Erro ao excluir canal do banco de dados: {e}")
        finally:
            cursor.close()
            bd.desconectar()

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
            registros = cursor.fetchall()
            colunas = [descricao[0] for descricao in cursor.decription]
            return colunas, registros
        except psycopg2.Error as erro:
            print(f"Erro ao buscar canais no banco de dados: {error}")
            return None
        finally:
            if cursor is not None:
                cursor.close()
            bd.desconectar()

    def excluir_todos(self):
        """
            Exclui todos os canais do banco de dados.

            Parâmetros:
            Nenhum.

            Retorno:
            Nenhum.
        """
        bd = aquisicao_dados(None)
        bd.conectar()
        cursor = bd.conn.cursor()
        try:
            cursor.execute("DELETE FROM canal;")
            bd.conn.commit()
            print("Todos os canais foram excluídos do banco de dados.")
        except Exception as e:
            print(f"Erro ao excluir todos os canais do banco de dados: {e}")
        finally:
            cursor.close()
            bd.desconectar()
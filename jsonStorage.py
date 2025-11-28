import json
from datetime import datetime
import os

class jsonStorage:
    """
        Classe para armazenar e gerenciar metadados de vídeos em arquivos JSON.
        
        Atributos:
        metadados (list): Lista de dicionários, cada dicionário contém metadados de um vídeo.
    """


    # Método construtor
    def __init__(self):
        self.matadados = None


    def salvar(self, metadados):
        """
            Salva os metadados em um arquivo JSON.

            Parâmetros:
            metadados (list): Lista de dicionários, cada dicionário contém metadados de um vídeo.

            Retorno:
            Nenhum.
        """
        self.metadados = metadados
        metadadosArquivo = None
        
        # Define o nome do arquivo JSON baseado no ID do canal
        nome_arquivo = self.metadados[0]['id_canal'] + ".json"
        caminho = os.path.join('json', nome_arquivo)
        os.makedirs(os.path.dirname(caminho), exist_ok=True)
        
        # Verifica se o arquivo já existe, lê e atualiza os metadados atuais (se existir)
        if os.path.exists(caminho):
            metadadosArquivo = self.ler(nome_arquivo)
            # Se o arquivo ja contém Metadados, atualiza ou adiciona novos vídeos
            if metadadosArquivo is not None:
                for novoVideo in self.metadados:
                    videoEncontrado = False
                    for i, videoAtual in enumerate(metadadosArquivo):
                        if novoVideo['id_video'] == videoAtual['id_video']:
                            videoEncontrado = True
                            metadadosArquivo[i] = novoVideo
                            break
                    if not videoEncontrado:
                        metadadosArquivo.append(novoVideo)
            # Se o arquivo não contém Metadados ou está vazio, usa os metadados atuais
            else:
                metadadosArquivo = self.metadados
        # Se o arquivo não existe, usa os metadados atuais
        else:
            metadadosArquivo = self.metadados

        #Abre o arquivo JSON e salva os metadados                
        try:
            with open(caminho, 'w') as arquivo:
                json.dump(metadadosArquivo, arquivo, indent=4)
            print(f"Metadados adicionados ou atualizados no aquivo {caminho} com sucesso!")
        # Tratamento de excessão para erros de IO
        except IOError as e:
            print(f"Houve um erro ao salvar ou atualizar os metadados no arquivo {nome_arquivo}: {e}")


    def ler(self, nome_arquivo):
        """
            Lê os metadados de um arquivo JSON.

            Parâmetros:
            nome_arquivo (str): Nome do arquivo JSON a ser lido.

            Retorno:
            metadados (list): Lista de dicionários, cada dicionário contém metadados de um vídeo.
        """
        metadadosAtuais = None
        caminho = os.path.join('json', nome_arquivo)
        try:
            with open(caminho, 'r') as arquivo:
                  metadadosAtuais = json.load(arquivo)
            print(f"Metadados lidos do arquivo {nome_arquivo} com sucesso!")
        # Tratamentos de excessão para erros de IO e JSON
        except FileNotFoundError:
            print(f"O arquivo {nome_arquivo} não foi encontrado.")
        except json.JSONDecodeError:
            print(f"Houve erro ao decodificar o JSON do arquivo {nome_arquivo}.")
        
        return metadadosAtuais
import os
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from dotenv import load_dotenv # Carrega as variáveis de ambiente do arquivo .env
load_dotenv()


class YoutubeAPICliente:
    """
        Classe para interagir com a API do YouTube e buscar metadados de vídeos de um canal específico.

        Atributos:
        api_key (str): Chave da API do YouTube.
        youtube (Resource): Objeto de recurso da API do YouTube.

        Métodos:
        buscar_videos_por_canal(canal_id): Busca vídeos de um canal específico pelo ID do canal.
        extrair_metadados(video_ids): Extrai metadados dos vídeos encontrados.
    """

    # Metodo construtor
    def __init__(self, api_key):
        self.api_key = api_key
        self.youtube = build('youtube', 'v3', developerKey=self.api_key)

    def buscar_videos_por_canal(self, canal_id):
        """
            Busca vídeos de um canal específico.

            Parâmetros:
            canal_id (str): ID do canal.

            Retorno:
            video_ids (list): Lista de IDs dos vídeos encontrados.
        """
        try:
            request = self.youtube.search().list(
                part='id',
                channelId=canal_id,
                maxResults=50,
                order='date'
            )
            response = request.execute()
            video_ids = [item['id']['videoId'] for item in response.get('items', []) if item['id']['kind'] == 'youtube#video'] # Verifica se cada item é vídeos, se sim, é armazenado na variável vídeo_ids.
            return video_ids
        # Exceção para tratar erros da API do YouTube:
        except HttpError as e:
            if e.resp.status == 403:
                print("Quota excedida. Tente novamente mais tarde.")
            elif e.resp.status == 404:
                print("Canal não encontrado.")
            else:
                print(f"Ocorreu um erro: {e}")
            return []

    # Extrai metadados dos vídeos encontrados (título, descrição, data de publicação, views e likes).
    def extrair_metadados(self, video_ids):
        """
            Extrai metadados de vídeos.

            Parametros:
            video-ids (list): Lista de IDs dos vídeos.

            Retorno:
            metadados (list): Lista de dicionários, cada dicionário contém metadados de um vídeo.
        """
        metadados = []
        try:
            request = self.youtube.videos().list(
                part='snippet,statistics',
                id=','.join(video_ids)
            )
            response = request.execute()
            for video in response.get('items', []):
                dados = {
                    'id_video': video['id'],
                    'titulo': video['snippet']['title'],
                    'descricao': video['snippet']['description'],
                    'data_publicacao': video['snippet']['publishedAt'],
                    'canal': video['snippet']['channelTitle'],
                    'id_canal': video['snippet']['channelId'],
                    'link': f"https://www.youtube.com/watch?v={video['id']}",
                    'reactions': None
                }
                reactions = (
                    {
                        "type": "viewCount",
                        "value": int(video['statistics'].get('viewCount', 0)),
                        "valueType": "number"
                    },
                    {
                        "type": "likeCount",
                        "value": int(video['statistics'].get('likeCount', 0)),
                        "valueType": "number"
                    },
                    {
                        "type": "favoriteCount",
                        "value": int(video['statistics'].get('favoriteCount', 0)),
                        "valueType": "number"
                    }
                )
                dados['reactions'] = reactions
                metadados.append(dados)
            return metadados
        # Tratamento de erros ao extrair metadados:
        except HttpError as e:
            print(f"Ocorreu um erro ao extrair metadados: {e}")
            return []
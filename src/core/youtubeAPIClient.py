import os
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from dotenv import load_dotenv # Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# Classe para interagir com a API do YouTube e buscar metadados de vídeos de um canal específico.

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
        
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Classe para interagir com a API do YouTube e buscar metadados de canais específicos.

class YouTubeChannelScraper:
    """
    Classe para extrair metadados de canais do YouTube usando a API oficial.
    """
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        # Inicializa o serviço da API do YouTube
        self.youtube = build('youtube', 'v3', developerKey=self.api_key)

    def obter_metadados_por_id(self, channel_id: str) -> dict:
        """
        Busca os metadados de um canal a partir do seu ID (ex: UC_x5XG1OV2P6uZZ5FSM9Ttw).
        """
        try:
            # Fazendo a requisição para a API
            request = self.youtube.channels().list(
                part="snippet,statistics",
                id=channel_id
            )
            response = request.execute()

            # Verificando se o canal foi encontrado
            if not response.get('items'):
                return {"erro": "Canal não encontrado. Verifique o ID."}

            # Extraindo os dados da resposta JSON
            channel_data = response['items'][0]
            snippet = channel_data.get('snippet', {})
            statistics = channel_data.get('statistics', {})

            # Consolidando o dicionário de metadados
            metadados = {
                "id_canal": channel_id,
                "titulo": snippet.get('title'),
                "descricao": snippet.get('description'),
                "data_criacao": snippet.get('publishedAt'),
                "pais": snippet.get('country', 'Não informado'),
                "inscritos": int(statistics.get('subscriberCount', 0)),
                "visualizacoes_totais": int(statistics.get('viewCount', 0)),
                "total_videos": int(statistics.get('videoCount', 0))
            }

            return metadados

        except HttpError as e:
            return {"erro": f"Erro de requisição HTTP: {e.resp.status} - {e.content}"}
        except Exception as e:
            return {"erro": f"Erro inesperado: {str(e)}"}
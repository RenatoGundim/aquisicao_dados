from dotenv import load_dotenv
from src.core.youtubeAPIClient import YoutubeAPICliente
from src.core.jsonStorage import jsonStorage
from src.core.aquisicao_dados import aquisicao_dados
from src.core.Canal import Canal
import os, time, sys, platform
load_dotenv()
jsonSt = jsonStorage()
api = os.getenv('YOUTUBE_API_KEY')

def buscar_metadados():
    """
        Busca metadados de vídeos de um canal espécifico do Youtube.

        Parâmetros:
        Nenhum.

        Retorno:
        Lista de dicionários: cada dicionário contém os metadados de um vídeo.
    """

    # Busca todos os canais do banco de dados
    print("Buscando canais no banco de dados...")
    canais = Canal()
    lista_canais = canais.buscar_todos()
    print(f"Foram encontrados {len(lista_canais)} canais no banco de dados.")
    print("Canais encontrados:")
    for canal in lista_canais:
        print(f"ID: {canal[0]} | Nome: {canal[1]}")
    print()
    id_canal = str(input("Digite o ID do canal do qual deseja buscar os metadados dos vídeos: "))
    print(f"ID do canal selecionado: {id_canal}\n")

    # Instancia o cliente da API do Youtube
    clienteYoutube = YoutubeAPICliente(api)

    # Busca os vídeos do canal, e extrai e retorna os metadados
    print("Buscando metadados de vídeos do canal Microsoft Clould")
    videos = clienteYoutube.buscar_videos_por_canal(id_canal)
    print(f"Foi localizados {len(videos)} vídeos no canal.")
    print("Extraindo metadados...")
    metadados = clienteYoutube.extrair_metadados(videos)
    return metadados


def salvar_metadados(metadados):
    """
        Salva a lista de metadados em um arquivo JSON e no banco de dados.

        Parâmetros:
        metadados (list): Lista de dicionários contendo os metadados dos vídeos.

        Retorno:
        Nenhum.
    """
    # Salva os metadados em um arquivo JSON
    print("Salvando metadados em um arquivo JSON...")
    jsonSt.salvar(metadados)

    # Salva os metadados no banco de dados
    print("Salvando metadados no banco de dados...")
    bd = aquisicao_dados(metadados[0]['id_canal'])
    bd.conectar()
    bd.criarTabelas() # Cria as tabelas necessárias no banco de dados, caso elas não existam.
    bd.inserirDados(f'{metadados[0]["id_canal"]}.json')
    bd.desconectar()


def ler_metadados():
    """
        Lê os metadados de um arquivo JSON.

        Parâmetros:
        Nenhum.

        Retorno:
        Lista de dicionários: cada dicionário contém os metadados de um vídeo.
    """
    canais = Canal();
    lista_canais = canais.buscar_todos()
    print("Canais disponíveis:")
    for canal in lista_canais:
        print(f"ID: {canal[0]} | Nome: {canal[1]}")
    id_canal = str(input("Digite o ID do canal do qual deseja ler os metadados salvos: "))
    print("Lendo metadados do arquivo JSON...")
    metadados = jsonSt.ler(f'{id_canal}.json')
    return metadados


def exibir_metadados(metadados):
    """
        Exibe os metadados dos vídeos no console.

        Parâmetros:
        metadados (list): Lista de dicionários contendo os metadados dos vídeos.

        Retorno:
        Nenhum.
    """
    print("Exibindo metadados:")
    for video in metadados:
        print('--'*50)
        print(f"Título: {video['titulo']} \n"
            f"ID do vídeo: {video['id_video']} \n"
            f"Tipo de dados: {video['descricao']} \n"
            f"Data da publicação: {video['data_publicacao']} \n"
            f"Canal: {video['canal']} \n"
            f"URL: {video['link']} \n"
            "\n"
            "Reações:")
        for reacao in video['reactions']:
            print( "    Tipo: contador de visualizações \n"
                f"    Valor: {reacao['value']} \n"
                "    Tipo de valor: número")
            print()
    print("Total de itens exibidos:", len(metadados))


# Função principal do aplicativo
def main():
    metadados = None

    # Limpa o console baseado no sistema operacional
    sistema = platform.system()
    if sistema == 'Linux':
        limparConsole = 'clear'
    elif sistema == 'Windows':
        limparConsole = 'cls'

    # Tela principal do aplicativo
    os.system(limparConsole)
    print("Bem vindo ao aplicativo de busca de metadados de vídeos do Youtube!")
    print("Este aplicativo busca metadados de vídeos do canal Microsoft Cloud e salva em um arquivo JSON e no banco de dados.\n")

    while True:
        start_time = time.time()
        print("O que deseja fazer?\n")
        print("1. Buscar metadados em um canal e salvá-los")
        print("2. Exibir metadados salvos de um canal.")
        print("3. Adicionar um canal")
        print("4. Sair do aplicativo.")
        print()
        opcao = str(input("Digite o número da opção desejada: "))
        if opcao == '1':
            os.system(limparConsole)
            metadados = buscar_metadados()
            salvar_metadados(metadados)
            input("Pressione Enter para continuar...")
            os.system(limparConsole)
        elif opcao == '2':
            os.system(limparConsole)
            metadados = ler_metadados()
            exibir_metadados(metadados)
            input("Pressione Enter para continuar...")
            os.system(limparConsole)
        elif opcao == '3':
            os.system(limparConsole)
            id_novo_canal = str(input("Digite o ID do canal que deseja adicionar: "))
            nome_novo_canal = str(input("Digite o nome do canal que deseja adicionar: "))
            novo_canal = Canal()
            novo_canal.adicionar(id_novo_canal, nome_novo_canal)
            input("Pressione Enter para continuar...")
            os.system(limparConsole)
        elif opcao == '4':
            print()
            print("Obrigado por usar o aplicativo. Até mais!")
            input("Pressione Enter para sair...")
            os.system(limparConsole)
            sys.exit()
        else:
            print()
            print("Opção inválida. Digite o número de uma das opções disponíveis.")
            input("Pressione Enter para continuar...")
            os.system(limparConsole)


if __name__ == "__main__":
    main()
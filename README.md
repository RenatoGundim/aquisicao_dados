# Projeto de Estágio: Coleta e Armazenamento de Dados da API do YouTube

## 📝 Descrição

Este projeto tem como objetivo desenvolver uma aplicação em Python para buscar dados de vídeos de canais do YouTube utilizando a YouTube Data API v3. Os dados coletados serão salvos inicialmente em arquivos JSON e posteriormente persistidos em um banco de dados PostgreSQL.

O projeto será dividido em duas etapas principais (sprints):
- **Sprint 1:** Busca e armazenamento local dos dados em JSON.
- **Sprint 2:** Persistência dos dados no banco de dados PostgreSQL.

---

## 🚀 Funcionalidades

- Autenticação e busca de vídeos por canal na API do YouTube.
- Extração dos metadados relevantes dos vídeos (título, descrição, data de publicação, etc).
- Salvamento dos dados em arquivos JSON com nomeação organizada.
- Modelagem e criação de tabela no PostgreSQL para armazenar os dados.
- Inserção dos dados do JSON no banco, com controle para evitar duplicações.
- Código estruturado em classes para facilitar manutenção e extensibilidade.

---

## ⚙️ Sugestões

- Python 3.10+
- PostgreSQL instalado, configurado e com um banco de dados vazio com o nome __aquisicao_dados__
- Biblioteca `requests`
- Biblioteca `psycopg2`
- Biblioteca `python-dotenv`

---

## Sistemas Operacionais testados:

- ZorinOS 17.3 Core

---

## 🛠️ Como executar

1. Clone este repositório:

   ```bash
   git clone https://github.com/seu-usuario/seu-repositorio.git
   cd seu-repositorio
   ```

   O diretório terá as seguintes estrutura:

   ```bash
   aquisicao_dados
   |-- gitignore
   |-- banco_dados.py # Módulo que armazena a classe que manipula o banco de dados
   |-- jsonStorage.py # Módulo que armazena a classe que manipula o arquivo json
   |-- main.py # Módulo principal
   |-- README.md
   |-- requirements.txt # Armazena os módulos e as versões que devem ser instalados no ambiente python
   |-- youtubeAPIClient.py # Módulo que armazena a classe que faz as buscas e extrai os metadados dos vídeos do Youtube
   ```

2. Abra o Terminal e entre no diretório ___aquisicao_dados___ e crie um ambiente virtual com o seguinte comando:

   ```bash
   python3 -m venv nome_do_ambiente
   ```

   Subtitua ___nome_do_ambiente___ pelo nome que você desejar dar ao ambiente

3. Ative o ambiente virtual usando o seguinte comando:

   ```bash
   source nome_da_ambiente/bin/activate
   ```

4. Configure as variáveis de ambiente:

   Crie um arquivo chamado .env no diretório ___aquisicao_dados___ e abra-o com um editor de texto. Dentro dele, coloque o seguite código:

   ```
   YOUTUBE_API_KEY=API do Youtube Client
   YOUTUBE_CHANNEL_ID=API de um canal do Youtube

   POSTGRES_HOST=*
   POSTGRES_DB=aquisicao_dados
   POSTGRES_USER=*
   POSTGRES_PASSWORD=*
   POSTGRES_PORT=*
   ```

   (*) Use as configurações especificadas na configurações do PostgreSQL.

5. Instale as bibliotecas e versões especificadas no arquivo __requirements.txt__:

   ```bash
      pip install -r requirements.txt
   ```

6. Para executar o aplicativo, é só usar o seguinte comando:

   ```bash
      python main.py
   ```
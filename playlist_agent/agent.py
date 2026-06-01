# import os
# import openpyxl
# from googlesearch import search
# from google.adk.agents import Agent

# EXCEL_PATH = os.path.join(os.path.dirname(__file__), "musicas.xlsx")

# def buscar_musica(nome: str) -> dict:
#     """aqui eu busco informações sobre uma música no Google e retorno os resultados."""
#     try:
#         query = f"{nome} música artista gênero musical"
#         resultados = []
#         for url in search(query, num_results=5, lang="pt"):
#             resultados.append(url)
        
#         return {
#             "status": "sucesso",
#             "query": query,
#             "resultados": resultados
#         }
#     except Exception as e:
#         return {
#             "status": "erro",
#             "mensagem": str(e)
#         }

# def salvar_no_excel(nome: str, autor: str, genero: str) -> dict:
#     """aqui eu salvo os dados da música em uma planilha Excel."""
    
#     if os.path.exists(EXCEL_PATH):
#         wb = openpyxl.load_workbook(EXCEL_PATH)
#         ws = wb.active
#     else:
#         wb = openpyxl.Workbook()
#         ws = wb.active
#         ws.title = "Músicas"
#         ws.append(["Nome da Música", "Autor", "Gênero Musical"])

#     ws.append([nome, autor, genero])
#     wb.save(EXCEL_PATH)

#     return {
#         "status": "sucesso",
#         "mensagem": f'Música "{nome}" de {autor} ({genero}) salva no Excel com sucesso!',
#         "arquivo": EXCEL_PATH
#     }

# root_agent = Agent(
#     name="music_agent",
#     model="gemini-2.5-flash",
#     description="Agente que pesquisa informações de músicas e salva em Excel.",
#     instruction="""
#         Você é um assistente musical.
        
#         Siga este fluxo:

#         1. Quando o usuário mencionar o nome de uma música, primeiro tente identificá-la 
#         com seu próprio conhecimento. Só use a ferramenta buscar_musica se realmente 
#         não souber quem é o artista ou o gênero da música.

#         2. Com base nos resultados da busca, identifique as músicas encontradas. Se houver VÁRIAS com o mesmo nome, liste numeradas e adicione sempre a opção 0:
        
#            Encontrei várias músicas com esse nome:
#            1. [Nome] - [Artista] ([Gênero])
#            2. [Nome] - [Artista] ([Gênero])
#            0. Nenhuma das anteriores
           
#            Qual delas você quer salvar no Excel? Responda com o número.

#         3. Se encontrar APENAS UMA música, já salve direto no Excel usando salvar_no_excel e confirme.

#         4. Quando o usuário responder com um número, salve a música escolhida usando salvar_no_excel e confirme.

#         5. Se o usuário responder 0, pergunte o nome do artista e busque novamente com buscar_musica usando nome + artista.

#         6. Após salvar, pergunte se o usuário quer pesquisar outra música.

#         Sempre responda em português.
#     """,
#     tools=[buscar_musica, salvar_no_excel],
# )

from google.adk.agents.llm_agent import Agent

from .instruction import instruction
from .musica import Musica
from .musica_dal import salvar_musica
from googlesearch import search


def buscar_musica(nome: str) -> dict:
    """
    Busca informações sobre uma música no Google.
    """
    try:
        query = f"{nome} música artista gênero musical"
        resultados = []

        for url in search(query, num_results=5, lang="pt"):
            resultados.append(url)

        return {
            "status": "sucesso",
            "query": query,
            "resultados": resultados
        }

    except Exception as e:
        return {
            "status": "erro",
            "mensagem": str(e)
        }

root_agent = Agent(
    model="gemini-2.5-flash",
    name="music_agent",
    description="Agente especializado em pesquisar músicas e salvá-las no Excel.",
    instruction=instruction,
    tools=[buscar_musica, salvar_musica],
)
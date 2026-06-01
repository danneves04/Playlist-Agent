import os
import openpyxl

from .musica import Musica

EXCEL_PATH = os.path.join(os.path.dirname(__file__), "musicas.xlsx")

def salvar_musica(musica: Musica) -> dict:

    colunas = ["nome", "autor", "genero"]

    if os.path.exists(EXCEL_PATH):
        workbook = openpyxl.load_workbook(EXCEL_PATH)
        sheet = workbook.active
    else:
        workbook = openpyxl.Workbook()
        sheet = workbook.active
        sheet.title = "Músicas"
        sheet.append(colunas)

    dados = musica.model_dump()

    linha = [
        dados.get(coluna, "")
        for coluna in colunas
    ]

    sheet.append(linha)

    workbook.save(EXCEL_PATH)

    return {
        "status": "sucesso",
        "mensagem": f'Música "{musica.nome}" salva com sucesso.'
    }
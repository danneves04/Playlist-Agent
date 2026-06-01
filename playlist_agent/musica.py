from pydantic import BaseModel, Field

class Musica(BaseModel):
    nome: str = Field(description="Nome da música.")
    autor: str = Field(description="Nome do artista ou banda.")
    genero: str = Field(description="Gênero musical da música.")
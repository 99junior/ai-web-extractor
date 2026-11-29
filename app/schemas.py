from pydantic import BaseModel, Field, HttpUrl

class ExtractionRequest(BaseModel):
    url: HttpUrl = Field(description="URL pública de la oferta laboral a extraer")

class OfertaLaboral(BaseModel):
    titulo_puesto: str = Field(description="Nombre del cargo o rol buscado")
    empresa: str = Field(description="Nombre de la empresa que contrata")
    modalidad: str = Field(description="Remoto, Híbrido, Presencial o No especificada")
    tecnologias: list[str] = Field(description="Lista limpia de lenguajes y herramientas")
    anos_experiencia_minimos: int = Field(
        description="Número entero de años requeridos. Si no se indica o es junior, poner 0"
    )
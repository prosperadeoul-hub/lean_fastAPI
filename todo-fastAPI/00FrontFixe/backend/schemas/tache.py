from pydantic import BaseModel, Field
from enum import Enum

class Etat(str, Enum):
    A_FAIRE = "A faire"
    EN_COURS = "En cours"
    TERMINEE = "Terminée"

class Tache(BaseModel):
    titre : str = Field(min_length = 5)
    description : str = Field(min_length = 5)
    etat : Etat
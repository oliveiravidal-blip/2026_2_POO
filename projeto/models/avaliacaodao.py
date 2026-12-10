from models.dao import DAO
from models.avaliacao import Avaliacao

class AvaliacaoDAO(DAO):
    def __init__(self):
        super().__init__("avaliacoes.json", Avaliacao)
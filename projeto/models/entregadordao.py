from models.dao import DAO
from models.entregador import Entregador

class EntregadorDAO(DAO):
    def __init__(self):
        super().__init__("entregadores.json", Entregador)
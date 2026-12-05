from models.dao import DAO
from models.venda import Venda

class VendaDAO(DAO):
    def __init__(self):
        super().__init__("vendas.json", Venda)
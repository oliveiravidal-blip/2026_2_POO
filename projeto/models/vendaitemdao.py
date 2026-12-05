from models.dao import DAO
from models.vendaitem import VendaItem

class VendaItemDAO(DAO):
    def __init__(self):
        super().__init__("vendaitens.json", VendaItem)
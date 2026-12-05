from models.dao import DAO
from models.categoria import Categoria

class CategoriaDAO(DAO):
    def __init__(self):
        super().__init__("categorias.json", Categoria)
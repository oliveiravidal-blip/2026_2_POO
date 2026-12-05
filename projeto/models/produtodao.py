from models.dao import DAO
from models.produto import Produto

class ProdutoDAO(DAO):
    def __init__(self):
        super().__init__("produtos.json", Produto)
    def reajustar(self, percentual):
        self._abrir()
        for p in self._objetos:
            novo_preco = p.get_preco() * (1 + percentual / 100)
            p.set_preco(novo_preco)
        self._salvar()
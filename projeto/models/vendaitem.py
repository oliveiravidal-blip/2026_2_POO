class VendaItem:
    def __init__(self, id, qtd, preco, id_venda, id_produto):
        self.set_id(id)
        self.set_qtd(qtd)
        self.set_preco(preco)
        self.set_id_venda(id_venda)
        self.set_id_produto(id_produto)

    def set_id(self, id):
        self.__id = id

    def get_id(self):
        return self.__id

    def set_qtd(self, qtd):
        if qtd <= 0:
            raise ValueError("A quantidade do item deve ser maior que zero.")
        self.__qtd = int(qtd)


    def get_qtd(self):
        return self.__qtd

    def set_preco(self, preco):
        if preco < 0:
            raise ValueError("O preço do item não pode ser negativo.")
        self.__preco = float(preco)

    def get_preco(self):
        return self.__preco

    def set_id_venda(self, id_venda):
        self.__id_venda = id_venda

    def get_id_venda(self):
        return self.__id_venda

    def set_id_produto(self, id_produto):
        if id_produto <= 0:
            raise ValueError("ID do produto deve ser válido.")
        self.__id_produto = id_produto

    def get_id_produto(self):
        return self.__id_produto

    def to_json(self):
        return {
            "id": self.__id,
            "qtd": self.__qtd,
            "preco": self.__preco,
            "id_venda": self.__id_venda,
            "id_produto": self.__id_produto
        }

    @staticmethod
    def from_json(dic):
        return VendaItem(dic["id"], dic["qtd"], dic["preco"], dic["id_venda"], dic["id_produto"])

    def __str__(self):
        return f"Item {self.__id} - Venda: {self.__id_venda} - Produto: {self.__id_produto} - Qtd: {self.__qtd} - Preço: R$ {self.__preco:.2f}"
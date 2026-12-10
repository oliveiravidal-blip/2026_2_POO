class Produto:
    def __init__(self, id, descricao, preco, estoque, id_categoria, imagem=""):
        self.set_id(id)
        self.set_descricao(descricao)
        self.set_preco(preco)
        self.set_estoque(estoque)
        self.set_id_categoria(id_categoria)
        self.set_imagem(imagem)

    def set_id(self, id):
        self.__id = id
        
    def get_id(self):
        return self.__id
    
    def set_descricao(self, descricao):
        if not descricao or descricao.strip() == "":
            raise ValueError("Descrição do produto não pode ser vazia.")
        self.__descricao = descricao

    def get_descricao(self):
        return self.__descricao
    
    def set_estoque(self, estoque):
        if estoque < 0:
            raise ValueError("O estoque do produto não pode ser negativo.")
        self.__estoque = int(estoque)
        
    def get_estoque(self):
        return self.__estoque

    def set_preco(self, preco):
        if preco < 0:
            raise ValueError("O preço do produto não pode ser negativo.")
        self.__preco = float(preco)
        
    def get_preco(self):
        return self.__preco
    
    def set_id_categoria(self, id_categoria):
        if id_categoria <= 0:
            raise ValueError("ID da categoria deve ser válido/positivo")
        self.__id_categoria = id_categoria
        
    def get_id_categoria(self):
        return self.__id_categoria
    
    def set_imagem(self, imagem):
        self.__imagem = imagem if imagem else "https://via.placeholder.com/150"

    def get_imagem(self):
        return self.__imagem
    
    def to_json(self):
        return {
            "id": self.__id,
            "descricao": self.__descricao,
            "preco": self.__preco,
            "estoque": self.__estoque,
            "id_categoria": self.__id_categoria,
            "imagem": self.__imagem
        }
    
    @staticmethod
    def from_json(dic):
        return Produto(
            dic["id"], 
            dic["descricao"], 
            dic["preco"], 
            dic["estoque"], 
            dic["id_categoria"],
            dic.get("imagem", "")
        )
    
    def __str__(self):
        return f"{self.__id} - {self.__descricao} - {self.__id_categoria} - {self.__preco} - {self.__estoque}"
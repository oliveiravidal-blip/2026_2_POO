from datetime import datetime

class Avaliacao:
    def __init__(self, id, id_venda, id_cliente, id_entregador, nota, comentario="", data=None):
        self.set_id(id)
        self.set_id_venda(id_venda)
        self.set_id_cliente(id_cliente)
        self.set_id_entregador(id_entregador)
        self.set_nota(nota)
        self.set_comentario(comentario)
        self.set_data(data if data else datetime.now())

    def set_id(self, id):
        self.__id = id
    def get_id(self):
        return self.__id

    def set_id_venda(self, id_venda):
        if id_venda <= 0:
            raise ValueError("ID da venda inválido.")
        self.__id_venda = id_venda
    def get_id_venda(self):
        return self.__id_venda

    def set_id_cliente(self, id_cliente):
        if id_cliente <= 0:
            raise ValueError("ID do cliente inválido.")
        self.__id_cliente = id_cliente
    def get_id_cliente(self):
        return self.__id_cliente

    def set_id_entregador(self, id_entregador):
        if id_entregador <= 0:
            raise ValueError("ID do entregador inválido.")
        self.__id_entregador = id_entregador
    def get_id_entregador(self):
        return self.__id_entregador

    def set_nota(self, nota):
        nota_int = int(nota)
        if nota_int < 1 or nota_int > 5:
            raise ValueError("A nota deve ser um valor entre 1 e 5 estrelas.")
        self.__nota = nota_int
    def get_nota(self):
        return self.__nota

    def set_comentario(self, comentario):
        self.__comentario = str(comentario).strip()
    def get_comentario(self):
        return self.__comentario

    def set_data(self, data):
        self.__data = data
    def get_data(self):
        return self.__data

    def to_json(self):
        data_str = self.__data.isoformat() if isinstance(self.__data, datetime) else str(self.__data)
        return {
            "id": self.__id,
            "id_venda": self.__id_venda,
            "id_cliente": self.__id_cliente,
            "id_entregador": self.__id_entregador,
            "nota": self.__nota,
            "comentario": self.__comentario,
            "data": data_str
        }

    @staticmethod
    def from_json(dic):
        data_obj = datetime.fromisoformat(dic["data"]) if isinstance(dic["data"], str) else dic["data"]
        return Avaliacao(
            dic["id"],
            dic["id_venda"],
            dic["id_cliente"],
            dic["id_entregador"],
            dic["nota"],
            dic.get("comentario", ""),
            data_obj
        )

    def __str__(self):
        return f"Avaliação #{self.__id} - Venda: #{self.__id_venda} | Nota: {'⭐' * self.__nota} ({self.__nota}/5)"
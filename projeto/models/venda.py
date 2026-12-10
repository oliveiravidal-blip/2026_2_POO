from datetime import datetime

class Venda:
    def __init__(self, id, data, carrinho, total, id_cliente, id_entregador=None, status_entrega="Realizado", nota_avaliacao=0):
        self.set_id(id)
        self.set_data(data)
        self.set_carrinho(carrinho)
        self.set_total(total)
        self.set_id_cliente(id_cliente)
        self.set_id_entregador(id_entregador)
        self.set_status_entrega(status_entrega)
        self.set_nota_avaliacao(nota_avaliacao)

    # --- Setters e Getters ---
    def set_id(self, id):
        self.__id = id
    def get_id(self):
        return self.__id

    def set_data(self, data):
        if isinstance(data, datetime) and data > datetime.now():
            raise ValueError("A data da venda não pode ser no futuro.")
        self.__data = data
    def get_data(self):
        return self.__data

    def set_carrinho(self, carrinho):
        self.__carrinho = bool(carrinho)
    def get_carrinho(self):
        return self.__carrinho

    def set_total(self, total):
        if total < 0:
            raise ValueError("O total da venda não pode ser negativo.")
        self.__total = float(total)
    def get_total(self):
        return self.__total

    def set_id_cliente(self, id_cliente):
        if id_cliente <= 0:
            raise ValueError("ID do cliente deve ser válido/positivo.")
        self.__id_cliente = id_cliente
    def get_id_cliente(self):
        return self.__id_cliente

    def set_id_entregador(self, id_entregador):
        self.__id_entregador = id_entregador
    def get_id_entregador(self):
        return self.__id_entregador

    def set_status_entrega(self, status):
        self.__status_entrega = status
    def get_status_entrega(self):
        return self.__status_entrega

    def set_nota_avaliacao(self, nota):
        self.__nota_avaliacao = int(nota)
    def get_nota_avaliacao(self):
        return self.__nota_avaliacao

    def to_json(self):
        data_str = self.__data.isoformat() if isinstance(self.__data, datetime) else str(self.__data)
        return {
            "id": self.__id,
            "data": data_str,
            "carrinho": self.__carrinho,
            "total": self.__total,
            "id_cliente": self.__id_cliente,
            "id_entregador": self.__id_entregador,
            "status_entrega": self.__status_entrega,
            "nota_avaliacao": self.__nota_avaliacao
        }

    @staticmethod
    def from_json(dic):
        data_obj = datetime.fromisoformat(dic["data"]) if isinstance(dic["data"], str) else dic["data"]
        return Venda(
            dic["id"],
            data_obj,
            dic["carrinho"],
            dic["total"],
            dic["id_cliente"],
            dic.get("id_entregador", None),
            dic.get("status_entrega", "Realizado"),
            dic.get("nota_avaliacao", 0)
        )

    def __str__(self):
        d_formatada = self.__data.strftime("%d/%m/%Y %H:%M") if isinstance(self.__data, datetime) else str(self.__data)
        status = "Carrinho Aberto" if self.__carrinho else f"Venda Finalizada | Entrega: {self.__status_entrega}"
        return f"Venda #{self.__id} - Cliente: {self.__id_cliente} - Data: {d_formatada} - Total: R$ {self.__total:.2f} - Status: {status}"
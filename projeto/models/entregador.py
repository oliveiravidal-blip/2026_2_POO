class Entregador:
    def __init__(self, id, nome, email, fone, senha, veiculo="Moto"):
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_fone(fone)
        self.set_senha(senha)
        self.set_veiculo(veiculo)

    def set_id(self, id): self.__id = id
    def get_id(self): return self.__id
    def set_nome(self, nome):
        if not nome: raise ValueError("Nome inválido")
        self.__nome = nome
    def get_nome(self): return self.__nome
    def set_email(self, email):
        if not email: raise ValueError("E-mail inválido")
        self.__email = email
    def get_email(self): return self.__email
    def set_fone(self, fone): self.__fone = fone
    def get_fone(self): return self.__fone
    def set_senha(self, senha):
        if not senha: raise ValueError("Senha inválida")
        self.__senha = senha
    def get_senha(self): return self.__senha
    def set_veiculo(self, veiculo): self.__veiculo = veiculo
    def get_veiculo(self): return self.__veiculo

    def to_json(self):
        return {"id": self.__id, "nome": self.__nome, "email": self.__email, "fone": self.__fone, "senha": self.__senha, "veiculo": self.__veiculo}

    @staticmethod
    def from_json(dic):
        return Entregador(dic["id"], dic["nome"], dic["email"], dic["fone"], dic["senha"], dic.get("veiculo", "Moto"))

    def __str__(self):
        return f"{self.__id} - {self.__nome} ({self.__veiculo}) - {self.__email}"
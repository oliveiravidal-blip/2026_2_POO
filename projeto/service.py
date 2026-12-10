from datetime import datetime
from models.cliente import Cliente
from models.clientedao import ClienteDAO
from models.categoria import Categoria
from models.categoriadao import CategoriaDAO
from models.produto import Produto
from models.produtodao import ProdutoDAO
from models.venda import Venda
from models.vendadao import VendaDAO
from models.vendaitem import VendaItem
from models.vendaitemdao import VendaItemDAO
from models.entregador import Entregador
from models.entregadordao import EntregadorDAO

class Service:
    @staticmethod
    def cliente_inserir(nome, email, fone, senha):
        for c in Service.cliente_listar():
            if c.get_email() == email:
                raise ValueError("Já existe um cliente cadastrado com este e-mail.")
        c = Cliente(0, nome, email, fone, senha)
        ClienteDAO().inserir(c)
    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha):
        for c in Service.cliente_listar():
            if c.get_email() == email and c.get_id() != id:
                raise ValueError("Já existe outro cliente usando este e-mail.")
        c = Cliente(id, nome, email, fone, senha)
        ClienteDAO().atualizar(c)
    @staticmethod
    def cliente_listar():
        return ClienteDAO().listar()
    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO().listar_id(id)        
    @staticmethod
    def cliente_excluir(id):
        for v in VendaDAO().listar():
            if v.get_id_cliente() == id:
                raise ValueError("Não é possível excluir cliente com compras ou carrinho vinculados.")
        ClienteDAO().excluir(id)
    @staticmethod
    def cliente_criar_admin():
        for c in Service.cliente_listar():
            if c.get_email() == "admin": return
        Service.cliente_inserir("admin", "admin", "fone", "1234")
    @staticmethod
    def cliente_autenticar(email, senha):
        for c in Service.cliente_listar():
            if c.get_email() == email and c.get_senha() == senha:
                return {"id": c.get_id(), "nome": c.get_nome()}
        return None      
    @staticmethod
    def categoria_inserir(descricao):
        for cat in Service.categoria_listar():
            if cat.get_descricao().lower() == descricao.lower():
                raise ValueError("Já existe uma categoria com esta descrição.")
        c = Categoria(0, descricao)
        CategoriaDAO().inserir(c)
    @staticmethod
    def categoria_listar():
        return CategoriaDAO().listar()
    @staticmethod
    def categoria_listar_id(id):
        return CategoriaDAO().listar_id(id)
    @staticmethod
    def categoria_atualizar(id, descricao):
        c = Categoria(id, descricao)
        CategoriaDAO().atualizar(c)
    @staticmethod
    def categoria_excluir(id):
        for p in Service.produto_listar():
            if p.get_id_categoria() == id:
                raise ValueError("Não é possível excluir categoria que possui produtos vinculados.")
        CategoriaDAO().excluir(id)  
    @staticmethod
    def produto_inserir(descricao, preco, estoque, id_categoria):
        for p in Service.produto_listar():
            if p.get_descricao().lower() == descricao.lower():
                raise ValueError("Já existe um produto cadastrado com esta descrição.")
        p = Produto(0, descricao, preco, estoque, id_categoria)
        ProdutoDAO().inserir(p)
    @staticmethod
    def produto_listar():
        return ProdutoDAO().listar()
    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO().listar_id(id)
    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, id_categoria):
        p = Produto(id, descricao, preco, estoque, id_categoria)
        ProdutoDAO().atualizar(p)
    @staticmethod
    def produto_excluir(id):
        for item in VendaItemDAO().listar():
            if item.get_id_produto() == id:
                raise ValueError("Não é possível excluir produto que está presente em carrinhos ou vendas.")
        ProdutoDAO().excluir(id)
    @staticmethod
    def produto_reajustar(percentual):
        if percentual == 0:
            raise ValueError("O percentual de reajuste deve ser diferente de zero.")
        ProdutoDAO().reajustar(percentual)
    @staticmethod
    def carrinho_inserir(id_cliente, id_produto, qtd):
        venda_aberta = None
        for v in VendaDAO().listar():
            if v.get_id_cliente() == id_cliente and v.get_carrinho():
                venda_aberta = v
                break

        if venda_aberta is None:
            venda_aberta = Venda(0, datetime.now(), True, 0.0, id_cliente)
            VendaDAO().inserir(venda_aberta)
        prod = ProdutoDAO().listar_id(id_produto)
        if prod is None:
            raise ValueError("Produto não encontrado.")

        item = VendaItem(0, qtd, prod.get_preco(), venda_aberta.get_id(), id_produto)
        VendaItemDAO().inserir(item)

        novo_total = venda_aberta.get_total() + (qtd * prod.get_preco())
        venda_aberta.set_total(novo_total)
        VendaDAO().atualizar(venda_aberta)
    @staticmethod
    def carrinho_listar(id_cliente):
        venda_aberta = None
        for v in VendaDAO().listar():
            if v.get_id_cliente() == id_cliente and v.get_carrinho():
                venda_aberta = v
                break

        if venda_aberta is None:
            return None, []

        itens = []
        for item in VendaItemDAO().listar():
            if item.get_id_venda() == venda_aberta.get_id():
                itens.append(item)

        return venda_aberta, itens
    @staticmethod
    def carrinho_comprar(id_cliente):
        venda_aberta, _ = Service.carrinho_listar(id_cliente)
        if venda_aberta is not None:
            venda_aberta.set_carrinho(False)
            venda_aberta.set_data(datetime.now())
            VendaDAO().atualizar(venda_aberta)
    @staticmethod
    def cliente_vendas(id_cliente):
        vendas = []
        for v in VendaDAO().listar():
            if v.get_id_cliente() == id_cliente and not v.get_carrinho():
                vendas.append(v)
        return vendas
    @staticmethod
    def venda_listar():
        vendas = []
        for v in VendaDAO().listar():
            if not v.get_carrinho():
                vendas.append(v)
        return vendas
    
    @staticmethod
    def entregador_inserir(nome, email, fone, senha, veiculo):
        for e in EntregadorDAO().listar():
            if e.get_email() == email: raise ValueError("E-mail de entregador já cadastrado")
        e = Entregador(0, nome, email, fone, senha, veiculo)
        EntregadorDAO().inserir(e)

    @staticmethod
    def entregador_autenticar(email, senha):
        for e in EntregadorDAO().listar():
            if e.get_email() == email and e.get_senha() == senha:
                return {"id": e.get_id(), "nome": e.get_nome(), "perfil": "entregador"}
        return None

    @staticmethod
    def venda_distribuir_entrega(id_venda, id_entregador):
        venda = VendaDAO().listar_id(id_venda)
        if venda is None: raise ValueError("Venda não encontrada")
        venda.set_id_entregador(id_entregador)
        venda.set_status_entrega("Enviado")
        VendaDAO().atualizar(venda)

    @staticmethod
    def entregador_minhas_entregas(id_entregador):
        return [v for v in VendaDAO().listar() if v.get_id_entregador() == id_entregador and not v.get_carrinho()]

    @staticmethod
    def venda_confirmar_entrega(id_venda):
        venda = VendaDAO().listar_id(id_venda)
        if venda is None: raise ValueError("Pedido não encontrado")
        venda.set_status_entrega("Entregue")
        VendaDAO().atualizar(venda)

    @staticmethod
    def cliente_avaliar_pedido(id_venda, nota):
        v = VendaDAO().listar_id(id_venda)
        if v is None: raise ValueError("Pedido não encontrado")
        if v.get_status_entrega() != "Entregue": raise ValueError("Só é possível avaliar pedidos já entregues")
        v.set_nota_avaliacao(nota)
        VendaDAO().atualizar(v)
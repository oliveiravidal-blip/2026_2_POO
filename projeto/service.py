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
from models.avaliacao import Avaliacao
from models.avaliacaodao import AvaliacaoDAO


class Service:
    # ==========================================
    # CLIENTE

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
            if c.get_email() == "admin": 
                return
        Service.cliente_inserir("admin", "admin", "fone", "1234")

    @staticmethod
    def cliente_autenticar(email, senha):
        for c in Service.cliente_listar():
            if c.get_email() == email and c.get_senha() == senha:
                return c  # Retorna o objeto Cliente em vez do dicionário dict
        return None

    # ==========================================
    # CATEGORIA

    @staticmethod
    def categoria_inserir(descricao):
        if not descricao.strip():
            raise ValueError("A descrição da categoria não pode ser vazia.")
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
        if not descricao.strip():
            raise ValueError("A descrição da categoria não pode ser vazia.")
        c = Categoria(id, descricao)
        CategoriaDAO().atualizar(c)

    @staticmethod
    def categoria_excluir(id):
        for p in ProdutoDAO().listar():
            if p.get_id_categoria() == id:
                raise ValueError("Não é possível excluir categoria associada a produtos.")
        CategoriaDAO().excluir(id)

    # ==========================================
    # PRODUTO

    @staticmethod
    def produto_inserir(descricao, preco, estoque, id_categoria, imagem=""):
        if preco < 0:
            raise ValueError("O preço não pode ser negativo.")
        if estoque < 0:
            raise ValueError("O estoque não pode ser negativo.")
        p = Produto(0, descricao, preco, estoque, id_categoria, imagem)
        ProdutoDAO().inserir(p)

    @staticmethod
    def produto_listar():
        return ProdutoDAO().listar()

    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO().listar_id(id)

    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, id_categoria, imagem=""):
        if preco < 0:
            raise ValueError("O preço não pode ser negativo.")
        if estoque < 0:
            raise ValueError("O estoque não pode ser negativo.")
        p = Produto(id, descricao, preco, estoque, id_categoria, imagem)
        ProdutoDAO().atualizar(p)

    @staticmethod
    def produto_excluir(id):
        for item in VendaItemDAO().listar():
            if item.get_id_produto() == id:
                raise ValueError("Não é possível excluir produto vinculado a vendas.")
        ProdutoDAO().excluir(id)

    @staticmethod
    def produto_reajustar(percentual):
        for p in ProdutoDAO().listar():
            novo_preco = p.get_preco() * (1 + percentual / 100)
            p.set_preco(novo_preco)
            ProdutoDAO().atualizar(p)

    # ==========================================
    # VENDA E CARRINHO

    @staticmethod
    def venda_listar():
        return VendaDAO().listar()
    
    @staticmethod
    def carrinho_inserir(id_cliente, id_produto, qtd):
        Service.venda_inserir_item(id_cliente, id_produto, qtd)

    @staticmethod
    def venda_carrinho_obter(id_cliente):
        for v in VendaDAO().listar():
            if v.get_id_cliente() == id_cliente and v.get_carrinho():
                return v
        v = Venda(0, datetime.now(), True, 0.0, id_cliente)
        VendaDAO().inserir(v)
        return v

    @staticmethod
    def venda_inserir_item(id_cliente, id_produto, qtd):
        if qtd <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")
            
        prod = ProdutoDAO().listar_id(id_produto)
        if prod is None or prod.get_estoque() < qtd:
            raise ValueError("Estoque insuficiente para este produto.")
            
        carrinho = Service.venda_carrinho_obter(id_cliente)
        
        itens = [i for i in VendaItemDAO().listar() if i.get_id_venda() == carrinho.get_id()]
        for i in itens:
            if i.get_id_produto() == id_produto:
                i.set_qtd(i.get_qtd() + qtd)
                VendaItemDAO().atualizar(i)
                Service._venda_recalcular_total(carrinho.get_id())
                return

        item = VendaItem(0, qtd, prod.get_preco(), carrinho.get_id(), id_produto)
        VendaItemDAO().inserir(item)
        Service._venda_recalcular_total(carrinho.get_id())

    @staticmethod
    def _venda_recalcular_total(id_venda):
        itens = [i for i in VendaItemDAO().listar() if i.get_id_venda() == id_venda]
        total = sum([i.get_qtd() * i.get_preco() for i in itens])
        venda = VendaDAO().listar_id(id_venda)
        if venda:
            venda.set_total(total)
            VendaDAO().atualizar(venda)

    @staticmethod
    def venda_comprar(id_cliente):
        carrinho = Service.venda_carrinho_obter(id_cliente)
        itens = [i for i in VendaItemDAO().listar() if i.get_id_venda() == carrinho.get_id()]
        
        if not itens:
            raise ValueError("O carrinho está vazio.")
            
        for item in itens:
            prod = ProdutoDAO().listar_id(item.get_id_produto())
            if prod.get_estoque() < item.get_qtd():
                raise ValueError(f"Estoque insuficiente de {prod.get_descricao()}.")
            prod.set_estoque(prod.get_estoque() - item.get_qtd())
            ProdutoDAO().atualizar(prod)

        carrinho.set_carrinho(False)
        carrinho.set_data(datetime.now())
        carrinho.set_status_entrega("Realizado")
        VendaDAO().atualizar(carrinho)
        
    @staticmethod
    def carrinho_listar(id_cliente):
        carrinho = Service.venda_carrinho_obter(id_cliente)
        itens = [i for i in VendaItemDAO().listar() if i.get_id_venda() == carrinho.get_id()]
        return carrinho, itens

    @staticmethod
    def carrinho_comprar(id_cliente):
        Service.venda_comprar(id_cliente)
        
    @staticmethod
    def cliente_vendas(id_cliente):
        return [v for v in VendaDAO().listar() if v.get_id_cliente() == id_cliente and not v.get_carrinho()]

    # ==========================================
    # ENTREGADOR E DISTRIBUIÇÃO DE ENTREGAS

    @staticmethod
    def entregador_inserir(nome, email, fone, senha, veiculo):
        if not nome.strip() or not email.strip() or not senha.strip() or not veiculo.strip():
            raise ValueError("Preencha todos os campos obrigatórios.")
            
        for e in EntregadorDAO().listar():
            if e.get_email() == email:
                raise ValueError("Já existe um entregador cadastrado com este e-mail.")
                
        entregador = Entregador(0, nome, email, fone, senha, veiculo)
        EntregadorDAO().inserir(entregador)

    @staticmethod
    def entregador_listar():
        return EntregadorDAO().listar()

    @staticmethod
    def entregador_listar_id(id):
        return EntregadorDAO().listar_id(id)

    @staticmethod
    def entregador_atualizar(id, nome, email, fone, senha, veiculo):
        if not nome or not email or not senha:
            raise ValueError("Preencha todos os campos obrigatórios.")
        for e in EntregadorDAO().listar():
            if e.get_email() == email and e.get_id() != id:
                raise ValueError("Este e-mail já pertence a outro entregador.")
        entregador = Entregador(id, nome, email, fone, senha, veiculo)
        EntregadorDAO().atualizar(entregador)

    @staticmethod
    def entregador_excluir(id):
        for v in VendaDAO().listar():
            if v.get_id_entregador() == id and v.get_status_entrega() == "Enviado":
                raise ValueError("Não é possível excluir entregador com entregas pendentes.")
        EntregadorDAO().excluir(id)

    @staticmethod
    def entregador_autenticar(email, senha):
        for e in EntregadorDAO().listar():
            if e.get_email() == email and e.get_senha() == senha:
                return e
        return None

    @staticmethod
    def venda_distribuir_entrega(id_venda, id_entregador):
        venda = VendaDAO().listar_id(id_venda)
        if not venda:
            raise ValueError("Pedido não encontrado.")
        entregador = EntregadorDAO().listar_id(id_entregador)
        if not entregador:
            raise ValueError("Entregador não encontrado.")
        venda.set_id_entregador(id_entregador)
        venda.set_status_entrega("Enviado")
        VendaDAO().atualizar(venda)

    @staticmethod
    def entregador_minhas_entregas(id_entregador):
        return [v for v in VendaDAO().listar() if v.get_id_entregador() == id_entregador and not v.get_carrinho()]

    @staticmethod
    def venda_confirmar_entrega(id_venda):
        venda = VendaDAO().listar_id(id_venda)
        if not venda:
            raise ValueError("Pedido não encontrado.")
        if venda.get_status_entrega() == "Entregue":
            raise ValueError("Este pedido já foi marcado como entregue.")
        venda.set_status_entrega("Entregue")
        VendaDAO().atualizar(venda)

    # ==========================================
    # AVALIAÇÃO DE ENTREGAS

    @staticmethod
    def avaliacao_inserir(id_venda, id_cliente, id_entregador, nota, comentario=""):
        venda = VendaDAO().listar_id(id_venda)
        if not venda:
            raise ValueError("Pedido não encontrado.")
        if venda.get_status_entrega() != "Entregue":
            raise ValueError("Apenas pedidos entregues podem ser avaliados.")
        for a in AvaliacaoDAO().listar():
            if a.get_id_venda() == id_venda:
                raise ValueError("Este pedido já foi avaliado.")
        avaliacao = Avaliacao(0, id_venda, id_cliente, id_entregador, nota, comentario)
        AvaliacaoDAO().inserir(avaliacao)

    @staticmethod
    def avaliacao_buscar_por_venda(id_venda):
        for a in AvaliacaoDAO().listar():
            if a.get_id_venda() == id_venda:
                return a
        return None

    @staticmethod
    def avaliacao_listar_por_entregador(id_entregador):
        return [a for a in AvaliacaoDAO().listar() if a.get_id_entregador() == id_entregador]

    @staticmethod
    def entregador_media_avaliacoes(id_entregador):
        avaliacoes = Service.avaliacao_listar_por_entregador(id_entregador)
        if not avaliacoes:
            return 0.0
        soma = sum([a.get_nota() for a in avaliacoes])
        return soma / len(avaliacoes)
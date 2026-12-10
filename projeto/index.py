import streamlit as st
from service import Service

from templates.loginui import LoginUI
from templates.abrircontaui import AbrirContaUI

from templates.manterclienteui import ManterClienteUI
from templates.mantercategoriaui import ManterCategoriaUI
from templates.manterprodutoui import ManterProdutoUI
from templates.reajustarprodutoui import ReajustarProdutoUI
from templates.manterentregadorui import ManterEntregadorUI 
from templates.distribuirentregaui import DistribuirEntregaUI 
from templates.perfilentregadorui import PerfilEntregadorUI

from templates.carrinhoui import CarrinhoUI
from templates.pedidosui import MeusPedidosUI

from templates.entregasui import MinhasEntregasUI 


class IndexUI:
    @staticmethod
    def main():
        Service.cliente_criar_admin()
        IndexUI.sidebar()

    @staticmethod
    def sidebar():
        if ("cliente_id" not in st.session_state or st.session_state["cliente_id"] is None) and \
           ("entregador_id" not in st.session_state or st.session_state["entregador_id"] is None):
            IndexUI.menu_visitante()
        else:
            if st.session_state.get("cliente_email") == "admin":
                IndexUI.menu_admin()
            elif "entregador_id" in st.session_state and st.session_state["entregador_id"] is not None:
                IndexUI.menu_entregador()
            else:
                IndexUI.menu_cliente()

    @staticmethod
    def menu_visitante():
        st.sidebar.header("Acesso ao Sistema")
        op = st.sidebar.selectbox("Menu", ["Entrar no Sistema", "Abrir Conta"])
        
        if op == "Entrar no Sistema":
            LoginUI.main()
        elif op == "Abrir Conta":
            AbrirContaUI.main()

    @staticmethod
    def menu_admin():
        st.sidebar.write(f"Logado como: **Admin**")
        op = st.sidebar.selectbox("Menu Admin", [
            "Manter Clientes",
            "Manter Entregadores",  
            "Manter Categorias",
            "Manter Produtos",
            "Reajustar Preços",
            "Distribuir Entregas", 
            "Listar Vendas",
            "Sair"
        ])
        
        if op == "Manter Clientes":
            ManterClienteUI.main()
        elif op == "Manter Entregadores":
            ManterEntregadorUI.main()
        elif op == "Manter Categorias":
            ManterCategoriaUI.main()
        elif op == "Manter Produtos":
            ManterProdutoUI.main()
        elif op == "Reajustar Preços":
            ReajustarProdutoUI.main()
        elif op == "Distribuir Entregas":
            DistribuirEntregaUI.main()
        elif op == "Listar Vendas":
            st.header("Vendas Realizadas")
            vendas = Service.venda_listar()
            if len(vendas) == 0:
                st.write("Nenhuma venda finalizada no sistema.")
            else:
                for v in vendas:
                    st.write(v)
        elif op == "Sair":
            IndexUI.logout()

    @staticmethod
    def menu_entregador():
        nome = st.session_state.get("entregador_nome", "Entregador")
        st.sidebar.write(f"Logado como: **{nome}**")
        
        op = st.sidebar.selectbox("Menu Entregador", [
            "Minhas Entregas",
            "Meu Perfil", 
            "Sair"
        ])
        
        if op == "Minhas Entregas":
            MinhasEntregasUI.main()
        elif op == "Meu Perfil":
            PerfilEntregadorUI.main()
        elif op == "Sair":
            IndexUI.logout()

    @staticmethod
    def menu_cliente():
        nome = st.session_state.get("cliente_nome", "Cliente")
        st.sidebar.write(f"Logado como: **{nome}**")
        
        op = st.sidebar.selectbox("Menu Cliente", [
            "Listar Produtos",
            "Ver Carrinho",
            "Minhas Compras",
            "Sair"
        ])
        
        if op == "Listar Produtos":
            st.header("Catálogo de Produtos")
            produtos = Service.produto_listar()
            if len(produtos) == 0:
                st.write("Nenhum produto cadastrado.")
            else:
                for p in produtos:
                    st.write(p)
        elif op == "Ver Carrinho":
            CarrinhoUI.main()
        elif op == "Minhas Compras":
            MeusPedidosUI.main()
        elif op == "Sair":
            IndexUI.logout()

    @staticmethod
    def logout():
        keys = ["cliente_id", "cliente_nome", "cliente_email", 
                "entregador_id", "entregador_nome", "entregador_email"]
        for key in keys:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()

if __name__ == "__main__":
    IndexUI.main()
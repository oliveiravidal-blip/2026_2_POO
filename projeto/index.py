import streamlit as st
from service import Service

from templates.loginui import LoginUI
from templates.abrircontaui import AbrirContaUI
from templates.manterclienteui import ManterClienteUI
from templates.manterentregadorui import ManterEntregadorUI
from templates.mantercategoriaui import ManterCategoriaUI
from templates.manterprodutoui import ManterProdutoUI
from templates.reajustarprodutoui import ReajustarProdutoUI
from templates.distribuirentregaui import DistribuirEntregaUI
from templates.carrinhoui import CarrinhoUI
from templates.pedidosui import MeusPedidosUI
from templates.entregasui import MinhasEntregasUI 
from templates.perfilentregadorui import PerfilEntregadorUI
from templates.perfilclienteui import PerfilClienteUI

class IndexUI:
    @staticmethod
    def sidebar():
        st.sidebar.title("Navegação")
        perfil = st.session_state.get("perfil", "Visitante")
        
        if perfil == "Visitante":
            IndexUI.menu_visitante()
        elif perfil == "Admin":
            IndexUI.menu_admin()
        elif perfil == "Cliente":
            IndexUI.menu_cliente()
        elif perfil == "Entregador":
            IndexUI.menu_entregador()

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
            "Meu Perfil",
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
        elif op == "Meu Perfil":
            PerfilClienteUI.main()
        elif op == "Sair":
            IndexUI.logout()

    @staticmethod
    def logout():
        keys = ["perfil", "cliente_id", "cliente_nome", "cliente_email", 
                "entregador_id", "entregador_nome", "entregador_email"]
        for key in keys:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()

    @staticmethod
    def main():
        IndexUI.sidebar()

if __name__ == "__main__":
    IndexUI.main()
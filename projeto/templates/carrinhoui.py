import streamlit as st
import pandas as pd
import time
from service import Service

class CarrinhoUI:
    @staticmethod
    def main():
        st.header("Meu Carrinho de Compras")
        
        id_cliente = st.session_state.get("cliente_id")
        if not id_cliente:
            st.error("Nenhum cliente logado no sistema.")
            return

        st.subheader("Adicionar Produto")
        produtos = Service.produto_listar()
        
        if len(produtos) == 0:
            st.write("Nenhum produto cadastrado no estoque.")
        else:
            op_produto = st.selectbox("Selecione o Produto", produtos)
            
            col1, col2 = st.columns([1, 3])
            with col1:
                if hasattr(op_produto, "get_imagem") and op_produto.get_imagem():
                    st.image(op_produto.get_imagem(), width=120)
            with col2:
                st.write(f"**{op_produto.get_descricao()}**")
                st.write(f"Preço: R$ {op_produto.get_preco():.2f}")

            qtd = st.number_input("Quantidade", min_value=1, step=1, value=1)
            
            if st.button("Adicionar ao Carrinho"):
                try:
                    id_produto = op_produto.get_id()
                    Service.carrinho_inserir(id_cliente, id_produto, qtd)
                    st.success("Produto adicionado ao carrinho com sucesso!")
                    time.sleep(1.5)
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

        st.divider()

        st.subheader("Itens no Carrinho Atual")
        venda_aberta, itens = Service.carrinho_listar(id_cliente)

        if venda_aberta is None or len(itens) == 0:
            st.info("Seu carrinho está vazio no momento.")
        else:
            tabela_itens = []
            for item in itens:
                prod = Service.produto_listar_id(item.get_id_produto())
                descricao = prod.get_descricao() if prod else f"Produto #{item.get_id_produto()}"
                subtotal = item.get_qtd() * item.get_preco()
                
                tabela_itens.append({
                    "Item ID": item.get_id(),
                    "Produto": descricao,
                    "Quantidade": item.get_qtd(),
                    "Preço Unitário (R$)": f"{item.get_preco():.2f}",
                    "Subtotal (R$)": f"{subtotal:.2f}"
                })

            df = pd.DataFrame(tabela_itens)
            st.dataframe(df, use_container_width=True)

            st.write(f"### **Total do Pedido: R$ {venda_aberta.get_total():.2f}**")

            if st.button("Finalizar Compra", type="primary"):
                try:
                    Service.carrinho_comprar(id_cliente)
                    st.success("Compra realizada com sucesso! Seu pedido foi confirmado.")
                    time.sleep(2)
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))
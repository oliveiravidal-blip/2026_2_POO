import streamlit as st
import pandas as pd
from service import Service
from models.vendaitemdao import VendaItemDAO

class MeusPedidosUI:
    @staticmethod
    def main():
        st.header("Minhas Compras")
        
        id_cliente = st.session_state.get("cliente_id")
        if not id_cliente:
            st.error("Nenhum cliente logado no sistema.")
            return

        vendas = Service.cliente_vendas(id_cliente)
        
        if len(vendas) == 0:
            st.info("Você ainda não realizou nenhuma compra.")
        else:
            for v in vendas:
                data_val = v.get_data()
                d_str = data_val.strftime("%d/%m/%Y %H:%M") if hasattr(data_val, 'strftime') else str(data_val)
                
                with st.expander(f"Pedido #{v.get_id()} | Data: {d_str} | Total: R$ {v.get_total():.2f}"):
                    itens_venda = [item for item in VendaItemDAO().listar() if item.get_id_venda() == v.get_id()]
                    
                    tabela_detalhes = []
                    for item in itens_venda:
                        prod = Service.produto_listar_id(item.get_id_produto())
                        descricao = prod.get_descricao() if prod else f"Produto #{item.get_id_produto()}"
                        subtotal = item.get_qtd() * item.get_preco()
                        
                        tabela_detalhes.append({
                            "Produto": descricao,
                            "Quantidade": item.get_qtd(),
                            "Preço Unitário (R$)": f"{item.get_preco():.2f}",
                            "Subtotal (R$)": f"{subtotal:.2f}"
                        })
                    
                    if tabela_detalhes:
                        df = pd.DataFrame(tabela_detalhes)
                        st.dataframe(df, use_container_width=True)
                    else:
                        st.write("Nenhum detalhe encontrado para este pedido.")
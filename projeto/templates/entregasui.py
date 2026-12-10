import streamlit as st
import pandas as pd
import time
from service import Service
from models.vendaitemdao import VendaItemDAO

class MinhasEntregasUI:
    @staticmethod
    def main():
        st.header("Minhas Entregas")
        
        id_entregador = st.session_state.get("entregador_id")
        if not id_entregador:
            st.error("Nenhum entregador logado no sistema.")
            return

        vendas = Service.entregador_minhas_entregas(id_entregador)
        
        if len(vendas) == 0:
            st.info("Você não possui nenhuma entrega atribuída no momento.")
        else:
            for v in vendas:
                data_val = v.get_data()
                d_str = data_val.strftime("%d/%m/%Y %H:%M") if hasattr(data_val, 'strftime') else str(data_val)
                cliente = Service.cliente_listar_id(v.get_id_cliente())
                nome_cliente = cliente.get_nome() if cliente else f"Cliente #{v.get_id_cliente()}"
                status = v.get_status_entrega()
                
                status_emoji = "🟢" if status == "Entregue" else "🚚"
                
                with st.expander(f"{status_emoji} Pedido #{v.get_id()} | Cliente: {nome_cliente} | Status: {status}"):
                    st.write(f"**Data do Pedido:** {d_str}")
                    st.write(f"**Valor Total:** R$ {v.get_total():.2f}")
                    if cliente:
                        st.write(f"**Telefone do Cliente:** {cliente.get_fone()}")
                    
                    st.write("---")
                    st.write("### Itens a Entregar:")
                    itens_venda = [item for item in VendaItemDAO().listar() if item.get_id_venda() == v.get_id()]
                    
                    for item in itens_venda:
                        prod = Service.produto_listar_id(item.get_id_produto())
                        descricao = prod.get_descricao() if prod else f"Produto #{item.get_id_produto()}"
                        st.write(f"- **{item.get_qtd()}x** {descricao} (R$ {item.get_preco():.2f})")
                    
                    st.write("---")
                    
                    if status != "Entregue":
                        if st.button(f"Confirmar Entrega do Pedido #{v.get_id()}", key=f"btn_entrega_{v.get_id()}", type="primary"):
                            try:
                                Service.venda_confirmar_entrega(v.get_id())
                                st.success("Entrega confirmada com sucesso!")
                                time.sleep(1.5)
                                st.rerun()
                            except ValueError as e:
                                st.error(str(e))
                    else:
                        st.success("Este pedido já foi entregue!")
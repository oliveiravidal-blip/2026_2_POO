import streamlit as st
import time
from service import Service
from models.vendaitemdao import VendaItemDAO

class DistribuirEntregaUI:
    @staticmethod
    def main():
        st.header("Distribuir Pedidos para Entrega")
        
        vendas = Service.venda_listar()
        vendas_pendentes = [
            v for v in vendas 
            if not v.get_carrinho() and v.get_status_entrega() == "Realizado"
        ]
        
        entregadores = Service.entregador_listar()
        
        if len(vendas_pendentes) == 0:
            st.info("Não há pedidos pendentes para distribuição no momento.")
            return
            
        if len(entregadores) == 0:
            st.warning("Cadastre ao menos um entregador na tela 'Manter Entregadores' antes de distribuir os pedidos.")
            return

        op_venda = st.selectbox("Selecione o Pedido Pendente", vendas_pendentes)
        
        cliente = Service.cliente_listar_id(op_venda.get_id_cliente())
        nome_cliente = cliente.get_nome() if cliente else f"Cliente #{op_venda.get_id_cliente()}"
        
        with st.expander(f"Detalhes do Pedido #{op_venda.get_id()} - Cliente: {nome_cliente}", expanded=True):
            st.write(f"**Data da Compra:** {op_venda.get_data()}")
            st.write(f"**Valor Total:** R$ {op_venda.get_total():.2f}")
            if cliente:
                st.write(f"**Contato:** {cliente.get_fone()} | {cliente.get_email()}")
            
            itens_venda = [item for item in VendaItemDAO().listar() if item.get_id_venda() == op_venda.get_id()]
            st.write("**Itens do Pedido:**")
            for item in itens_venda:
                prod = Service.produto_listar_id(item.get_id_produto())
                desc = prod.get_descricao() if prod else f"Produto #{item.get_id_produto()}"
                st.write(f"- {item.get_qtd()}x {desc} (R$ {item.get_preco():.2f})")

        st.divider()

        op_entregador = st.selectbox("Selecione o Entregador Responsável", entregadores)

        if st.button("Distribuir Entrega", type="primary"):
            try:
                id_venda = op_venda.get_id()
                id_entregador = op_entregador.get_id()
                
                Service.venda_distribuir_entrega(id_venda, id_entregador)
                
                st.success(f"Pedido #{id_venda} atribuído com sucesso ao entregador {op_entregador.get_nome()}!")
                time.sleep(1.5)
                st.rerun()
            except ValueError as e:
                st.error(str(e))
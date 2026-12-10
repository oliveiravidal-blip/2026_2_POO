import streamlit as st
import pandas as pd
import time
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
                status_entrega = v.get_status_entrega() if hasattr(v, "get_status_entrega") else "Realizado"
                
                with st.expander(f"Pedido #{v.get_id()} | Data: {d_str} | Status: {status_entrega} | Total: R$ {v.get_total():.2f}"):
                    itens_venda = [item for item in VendaItemDAO().listar() if item.get_id_venda() == v.get_id()]
                    
                    if not itens_venda:
                        st.write("Nenhum detalhe encontrado para este pedido.")
                    else:
                        st.write("### Itens do Pedido:")
                        for item in itens_venda:
                            prod = Service.produto_listar_id(item.get_id_produto())
                            descricao = prod.get_descricao() if prod else f"Produto #{item.get_id_produto()}"
                            imagem_url = prod.get_imagem() if (prod and hasattr(prod, "get_imagem")) else ""
                            subtotal = item.get_qtd() * item.get_preco()
                            
                            col1, col2 = st.columns([1, 4])
                            with col1:
                                if imagem_url:
                                    st.image(imagem_url, width=80)
                                else:
                                    st.write("*Sem imagem*")
                            with col2:
                                st.write(f"**{descricao}**")
                                st.write(f"Qtd: {item.get_qtd()} | Preço un.: R$ {item.get_preco():.2f} | Subtotal: R$ {subtotal:.2f}")
                            st.divider()

                    # ==========================================
                    # ⭐ SEÇÃO DE AVALIAÇÃO DA ENTREGA
                    # ==========================================
                    if status_entrega == "Entregue":
                        st.subheader("⭐ Avaliação da Entrega")
                        
                        entregador = Service.entregador_listar_id(v.get_id_entregador()) if v.get_id_entregador() else None
                        nome_entregador = entregador.get_nome() if entregador else "Entregador"
                        
                        avaliacao = Service.avaliacao_buscar_por_venda(v.get_id())
                        
                        if avaliacao is None:
                            st.write(f"Como foi o serviço prestado por **{nome_entregador}**?")
                            
                            nota = st.select_slider(
                                "Nota da entrega:",
                                options=[1, 2, 3, 4, 5],
                                value=5,
                                format_func=lambda x: f"{'⭐' * x} ({x}/5)",
                                key=f"slider_nota_{v.get_id()}"
                            )
                            
                            comentario = st.text_input(
                                "Comentário sobre a entrega (opcional):", 
                                key=f"txt_comentario_{v.get_id()}"
                            )
                            
                            if st.button("Enviar Avaliação", key=f"btn_avaliar_{v.get_id()}", type="primary"):
                                try:
                                    Service.avaliacao_inserir(
                                        v.get_id(),
                                        id_cliente,
                                        v.get_id_entregador(),
                                        nota,
                                        comentario
                                    )
                                    st.success(f"Avaliação da entrega enviada com sucesso!")
                                    time.sleep(1.5)
                                    st.rerun()
                                except ValueError as e:
                                    st.error(str(e))
                        else:
                            st.info(f"Sua avaliação para **{nome_entregador}**: {'⭐' * avaliacao.get_nota()} ({avaliacao.get_nota()}/5)")
                            if avaliacao.get_comentario():
                                st.write(f"*Comentário:* \"{avaliacao.get_comentario()}\"")
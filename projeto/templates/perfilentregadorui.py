import streamlit as st
import time
from service import Service

class PerfilEntregadorUI:
    @staticmethod
    def main():
        st.header("Perfil - Entregador")
        
        id_entregador = st.session_state.get("entregador_id")
        if not id_entregador:
            st.error("Nenhum entregador logado no sistema.")
            return

        entregador = Service.entregador_listar_id(id_entregador)
        if entregador is None:
            st.error("Entregador não encontrado no cadastro.")
            return

        st.subheader("Visualizar / Alterar Dados")
        
        nome = st.text_input("Nome completo", entregador.get_nome())
        email = st.text_input("E-mail de acesso", entregador.get_email())
        fone = st.text_input("Telefone de contato", entregador.get_fone())
        senha = st.text_input("Senha", entregador.get_senha(), type="password")
        
        opcoes_veiculo = ["Moto", "Carro", "Bicicleta", "Outro"]
        veiculo_atual = entregador.get_veiculo() if hasattr(entregador, "get_veiculo") else "Moto"
        idx_v = opcoes_veiculo.index(veiculo_atual) if veiculo_atual in opcoes_veiculo else 0
        
        veiculo = st.selectbox("Meio de Transporte / Veículo", opcoes_veiculo, index=idx_v)

        if st.button("Salvar Alterações", type="primary"):
            try:
                Service.entregador_atualizar(id_entregador, nome, email, fone, senha, veiculo)
                
                st.session_state["entregador_nome"] = nome
                st.session_state["entregador_email"] = email
                
                st.success("Perfil atualizado com sucesso!")
                time.sleep(1.5)
                st.rerun()
            except ValueError as e:
                st.error(str(e))
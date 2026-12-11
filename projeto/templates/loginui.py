import streamlit as st
import time
from service import Service

class LoginUI:
    @staticmethod
    def main():
        st.header("Entrar no Sistema")
        
        email = st.text_input("Informe o e-mail")
        senha = st.text_input("Informe a senha", type="password")
        
        if st.button("Entrar", type="primary"):
            cliente = Service.cliente_autenticar(email, senha)
            if cliente:
                if cliente.get_email() == "admin":
                    st.session_state["perfil"] = "Admin"
                else:
                    st.session_state["perfil"] = "Cliente"
                    
                st.session_state["cliente_id"] = cliente.get_id()
                st.session_state["cliente_nome"] = cliente.get_nome()
                st.success(f"Bem-vindo(a), {cliente.get_nome()}!")
                time.sleep(1)
                st.rerun()
                return

            entregador = Service.entregador_autenticar(email, senha)
            if entregador:
                st.session_state["perfil"] = "Entregador"
                st.session_state["entregador_id"] = entregador.get_id()
                st.session_state["entregador_nome"] = entregador.get_nome()
                st.success(f"Bem-vindo(a), Entregador(a) {entregador.get_nome()}!")
                time.sleep(1)
                st.rerun()
                return

            st.error("E-mail ou senha inválidos.")
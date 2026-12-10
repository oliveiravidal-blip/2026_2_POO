import streamlit as st
import time
from service import Service

class LoginUI:
    @staticmethod
    def main():
        st.header("Entrar no Sistema")
        
        email = st.text_input("E-mail")
        senha = st.text_input("Senha", type="password")
        
        if st.button("Entrar", type="primary"):
            if not email or not senha:
                st.error("Informe o e-mail e a senha.")
                return

            cliente = Service.cliente_autenticar(email, senha)
            if cliente is not None:
                st.session_state["cliente_id"] = cliente.get_id()
                st.session_state["cliente_nome"] = cliente.get_nome()
                st.session_state["cliente_email"] = cliente.get_email()
                st.success(f"Bem-vindo(a), {cliente.get_nome()}!")
                time.sleep(1)
                st.rerun()
                return

            entregador = Service.entregador_autenticar(email, senha)
            if entregador is not None:
                st.session_state["entregador_id"] = entregador.get_id()
                st.session_state["entregador_nome"] = entregador.get_nome()
                st.session_state["entregador_email"] = entregador.get_email()
                st.success(f"Bem-vindo(a), {entregador.get_nome()}!")
                time.sleep(1)
                st.rerun()
                return

            st.error("E-mail ou senha inválidos.")
import streamlit as st
import time
from service import Service

class LoginUI:
    @staticmethod
    def main():
        st.header("Entrar no Sistema")
        
        email = st.text_input("Informe o e-mail")
        senha = st.text_input("Informe a senha", type="password")
        
        if st.button("Entrar"):
            c = Service.cliente_autenticar(email, senha)
            if c is None:
                st.error("E-mail ou senha inválidos!")
            else:
                st.session_state["cliente_id"] = c["id"]
                st.session_state["cliente_nome"] = c["nome"]
                st.session_state["cliente_email"] = email
                
                st.success(f"Bem-vindo(a), {c['nome']}!")
                time.sleep(2)
                st.rerun()
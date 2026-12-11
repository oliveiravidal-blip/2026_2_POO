import streamlit as st
import time
from service import Service

class AbrirContaUI:
    @staticmethod
    def main():
        st.header("Abrir Conta")
        
        perfil = st.radio("Deseja se cadastrar como:", ["Cliente", "Entregador"])
        
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        fone = st.text_input("Informe o telefone")
        senha = st.text_input("Informe a senha", type="password")
        
        veiculo = ""
        if perfil == "Entregador":
            veiculo = st.text_input("Informe o veículo (ex: Moto, Bicicleta, Carro)")

        if st.button("Cadastrar", type="primary"):
            try:
                if perfil == "Cliente":
                    Service.cliente_inserir(nome, email, fone, senha)
                    st.success("Conta de Cliente criada com sucesso! Faça login para continuar.")
                else:
                    if not veiculo.strip():
                        raise ValueError("Informe o veículo para o cadastro de entregador.")
                    Service.entregador_inserir(nome, email, fone, senha, veiculo)
                    st.success("Conta de Entregador criada com sucesso! Faça login para continuar.")
                
                time.sleep(1.5)
                st.rerun()
            except ValueError as e:
                st.error(str(e))
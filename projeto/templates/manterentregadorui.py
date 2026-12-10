import streamlit as st
import pandas as pd
import time 
from service import Service

class ManterEntregadorUI:
    @staticmethod
    def main():
        st.header("Cadastro de Entregadores")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterEntregadorUI.listar()
        with tab2: ManterEntregadorUI.inserir()
        with tab3: ManterEntregadorUI.atualizar()
        with tab4: ManterEntregadorUI.excluir()
        
    @staticmethod
    def listar():
        entregadores = Service.entregador_listar()
        if len(entregadores) == 0: 
            st.write("Nenhum entregador cadastrado")
        else:
            list_dic = [obj.to_json() for obj in entregadores]
            df = pd.DataFrame(list_dic)
            st.dataframe(df, use_container_width=True)

    @staticmethod
    def inserir():
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        fone = st.text_input("Informe o fone")
        senha = st.text_input("Informe a senha", type="password")
        veiculo = st.selectbox("Selecione o veículo", ["Moto", "Carro", "Bicicleta", "Outro"])
        
        if st.button("Inserir"):
            try:
                Service.entregador_inserir(nome, email, fone, senha, veiculo)
                st.success("Entregador inserido com sucesso!")
                time.sleep(1.5)
                st.rerun()
            except ValueError:
                st.error("Erro nessa operação")

    @staticmethod            
    def atualizar():
        entregadores = Service.entregador_listar()
        if len(entregadores) == 0: 
            st.write("Nenhum entregador cadastrado")
        else:
            op = st.selectbox("Atualização de entregadores", entregadores)
            nome = st.text_input("Novo nome", op.get_nome())
            email = st.text_input("Novo e-mail", op.get_email())
            fone = st.text_input("Novo fone", op.get_fone())
            senha = st.text_input("Informe a senha", op.get_senha(), type="password")
            
            opcoes_veiculo = ["Moto", "Carro", "Bicicleta", "Outro"]
            idx_v = opcoes_veiculo.index(op.get_veiculo()) if hasattr(op, "get_veiculo") and op.get_veiculo() in opcoes_veiculo else 0
            veiculo = st.selectbox("Novo veículo", opcoes_veiculo, index=idx_v)

            if st.button("Atualizar"):
                try:
                    id = op.get_id()
                    Service.entregador_atualizar(id, nome, email, fone, senha, veiculo)
                    st.success("Entregador atualizado com sucesso!")
                    time.sleep(1.5)
                    st.rerun()
                except ValueError:
                    st.error("Erro nessa operação")

    @staticmethod
    def excluir():
        entregadores = Service.entregador_listar()
        if len(entregadores) == 0: 
            st.write("Nenhum entregador cadastrado")
        else:
            op = st.selectbox("Exclusão de entregadores", entregadores)
            if st.button("Excluir"):
                try:
                    id = op.get_id()
                    Service.entregador_excluir(id)
                    st.success("Entregador excluído com sucesso!")
                    time.sleep(1.5)
                    st.rerun()
                except ValueError:
                    st.error("Erro nessa operação")
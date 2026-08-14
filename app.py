import streamlit as st
import re
from decimal import Decimal, InvalidOperation
from datetime import datetime

def cpf_valido(cpf):
    cpf = re.sub(r"\D", "", cpf)
    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False
    for n in range(9, 11):
        soma = sum(int(cpf[i]) * (n + 1 - i) for i in range(n))
        digito = (soma * 10) % 11
        if digito == 10:
            digito = 0
        if digito != int(cpf[n]):
            return False
    return True

def formatar_brl(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

st.set_page_config(page_title="Simulador de Pix", page_icon="💸", layout="centered")

st.title("💸 Simulador de Pix")
st.markdown("<h5 style='color: tomato;'>⚠️ Ambiente de teste: nenhuma transação real é realizada.</h5>", unsafe_allow_html=True)
st.write("---")

with st.form("pix_form", clear_on_submit=True):
    nome = st.text_input("Nome do destinatário:")
    cpf = st.text_input("CPF do destinatário (com ou sem pontuação):")
    valor_txt = st.text_input("Valor (R$):", placeholder="Ex: 150,00")
    submit = st.form_submit_button("SIMULAR PIX", use_container_width=True)

if submit:
    cpf_limpo = cpf.strip()
    nome_limpo = nome.strip()
    valor_limpo = valor_txt.strip().replace(",", ".")
    erros = False

    if not nome_limpo:
        st.error("Erro: Informe o nome do destinatário.")
        erros = True
        
    if not cpf_valido(cpf_limpo):
        st.error("Erro: CPF inválido.")
        erros = True
        
    try:
        valor = Decimal(valor_limpo)
        if valor <= 0:
            raise InvalidOperation
    except InvalidOperation:
        st.error("Erro: Informe um valor válido maior que zero (ex: 50,00).")
        erros = True

    if not erros:
        agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        st.success("✅ Simulação realizada com sucesso!")
        st.info(f"""
        **COMPROVANTE DE SIMULAÇÃO**\n
        **Destinatário:** {nome_limpo}  
        **CPF:** {cpf_limpo}  
        **Valor:** {formatar_brl(valor)}  
        **Data/hora:** {agora}  \n
        *STATUS: SIMULADO — NENHUM DINHEIRO FOI TRANSFERIDO.*
        """)
      

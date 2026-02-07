import streamlit as st
import pandas as pd

st.set_page_config(page_title="Dashboard de Produtos V2", layout="wide")

st.title("📦 Dashboard Produtos")

# =========================
# ESTADO DA SESSÃO
# =========================
if "produtos" not in st.session_state:
    st.session_state.produtos = pd.DataFrame(
        columns=["Produto", "Valor Unitário", "Quantidade", "Valor Total"]
    )

# =========================
# FORMULÁRIO DE CADASTRO
# =========================
st.subheader("➕ Adicionar Produto")

with st.form("form_produto"):
    nome = st.text_input("Nome do produto")
    valor = st.number_input("Valor unitário (R$)", min_value=0.0, format="%.2f")
    quantidade = st.number_input("Quantidade", min_value=1, step=1)

    adicionar = st.form_submit_button("Adicionar")

    if adicionar:
        if nome.strip() == "":
            st.warning("Digite o nome do produto!")
        else:
            valor_total = valor * quantidade

            novo = pd.DataFrame([{
                "Produto": nome,
                "Valor Unitário": valor,
                "Quantidade": quantidade,
                "Valor Total": valor_total
            }])

            st.session_state.produtos = pd.concat(
                [st.session_state.produtos, novo],
                ignore_index=True
            )

            st.success("Produto adicionado!")

# =========================
# LAYOUT PRINCIPAL
# =========================
col1, col2 = st.columns([3, 1])

# =========================
# TABELA EDITÁVEL
# =========================
with col1:
    st.subheader("📋 Produtos")

    edited_df = st.data_editor(
        st.session_state.produtos,
        num_rows="dynamic",
        use_container_width=True
    )

    # Recalcula o valor total se editar valor ou quantidade
    if not edited_df.equals(st.session_state.produtos):
        edited_df["Valor Total"] = (
            edited_df["Valor Unitário"] * edited_df["Quantidade"]
        )
        st.session_state.produtos = edited_df

# =========================
# TOTAL GERAL + AÇÕES
# =========================
with col2:
    st.subheader("💰 Resumo")

    total_geral = st.session_state.produtos["Valor Total"].sum()

    st.metric("Total Geral", f"R$ {total_geral:,.2f}")

    st.divider()

    if st.button("🗑 Limpar tudo"):
        st.session_state.produtos = st.session_state.produtos.iloc[0:0]
        st.success("Tabela limpa!")

    st.divider()

    if not st.session_state.produtos.empty:
        csv = st.session_state.produtos.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇ Baixar CSV",
            data=csv,
            file_name="produtos.csv",
            mime="text/csv"
        )


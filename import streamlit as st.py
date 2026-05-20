import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Montagem de PC",
    page_icon="🖥️",
    layout="wide"
)

st.title("🖥️ Orçamento de Computadores")

def moeda(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

pecas = {
    "Placa-mãe": [
        ("ASUS TUF B550M", 899.90),
        ("Gigabyte A520M", 599.90),
        ("MSI B760M", 1299.90)
    ],

    "Memória RAM": [
        ("16GB DDR4", 299.90),
        ("32GB DDR4", 549.90),
        ("32GB DDR5", 899.90)
    ],

    "Processador": [
        ("Ryzen 5 5600", 799.90),
        ("Ryzen 7 5800X", 1399.90),
        ("Intel i5 14600K", 1899.90)
    ],

    "Placa de vídeo": [
        ("RTX 4060", 2199.90),
        ("RTX 4070", 3899.90),
        ("RX 7600", 1999.90)
    ],

    "Armazenamento": [
        ("SSD 500GB", 249.90),
        ("SSD 1TB", 449.90),
        ("HD 2TB", 399.90)
    ],

    "Fonte": [
        ("500W Bronze", 299.90),
        ("650W Gold", 499.90),
        ("850W Modular", 799.90)
    ],

    "Gabinete": [
        ("Gabinete RGB", 349.90),
        ("Mid Tower", 249.90),
        ("Premium Vidro", 599.90)
    ],

    "Cooler": [
        ("Air Cooler", 149.90),
        ("Water Cooler 240mm", 499.90),
        ("Water Cooler 360mm", 799.90)
    ],

    "Monitor": [
        ("24 Full HD", 699.90),
        ("27 QHD", 1499.90),
        ("32 4K", 2599.90)
    ],

    "Teclado e Mouse": [
        ("Kit Básico", 149.90),
        ("Kit Gamer", 399.90),
        ("Kit Mecânico", 799.90)
    ],

    "Sistema Operacional": [
        ("Windows 11 Home", 699.90),
        ("Windows 11 Pro", 999.90),
        ("Linux Ubuntu", 0.00)
    ],

    "Periféricos": [
        ("Headset", 299.90),
        ("Webcam", 249.90),
        ("Caixa de Som", 199.90)
    ]
}

dados = {}
valor_total = 0

col1, col2 = st.columns([2, 1])

with col1:

    for categoria, itens in pecas.items():

        nomes = []

        for item in itens:
            nomes.append(item[0])

        escolha = st.selectbox(
            categoria,
            nomes
        )

        preco = 0

        for nome, valor in itens:

            if nome == escolha:
                preco = valor

        dados[categoria] = {
            "produto": escolha,
            "valor": preco
        }

        valor_total += preco

with col2:

    tabela = []

    for categoria, item in dados.items():

        tabela.append({
            "Categoria": categoria,
            "Produto": item["produto"],
            "Preço": moeda(item["valor"])
        })

    df = pd.DataFrame(tabela)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.metric(
        "Total",
        moeda(valor_total)
    )

st.divider()

if st.button("Gerar orçamento"):

    texto = f"ORÇAMENTO DE COMPUTADOR\n\n"

    for categoria, item in dados.items():

        linha = f"{categoria}: {item['produto']} - {moeda(item['valor'])}\n"

        texto += linha

    texto += f"\nTOTAL: {moeda(valor_total)}"

    st.download_button(
        "Baixar arquivo",
        texto,
        file_name="orcamento.txt",
        mime="text/plain"
    )
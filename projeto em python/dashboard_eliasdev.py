"""
EliasDev — Dashboard de Gestao de Equipamentos Industriais
Autor: Jose Elias Neto

Dashboard interativo em Streamlit construido sobre a mesma camada de dados
(equipamentos.json) do sistema de linha de comando original, adicionando
graficos, filtros, indicadores e um fluxo de cadastro/edicao/exclusao
totalmente visual.
"""

import json
import os
from datetime import datetime

import pandas as pd
import plotly.express as px
import streamlit as st

# ----------------------------------------------------------------------
# Caminhos e constantes
# ----------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "equipamentos.json")

COLOR_PRIMARY = "#2a78d6"   # categorico slot 1 (azul) - serie unica
COLOR_SECONDARY = "#1baf7a"  # categorico slot 2 (aqua)
COLOR_GOOD = "#0ca30c"       # status: concluido
COLOR_WARNING = "#fab219"    # status: em andamento
STATUS_LABELS = {True: "Concluido", False: "Em andamento"}
STATUS_COLORS = {"Concluido": COLOR_GOOD, "Em andamento": COLOR_WARNING}

# ----------------------------------------------------------------------
# Camada de dados (mesma logica/formato do sistema original em CLI)
# ----------------------------------------------------------------------
def validar_equipamento(equipamento):
    if not isinstance(equipamento, dict):
        return False
    campos_obrigatorios = ("nome", "valor", "conclusao", "historico")
    if not all(campo in equipamento for campo in campos_obrigatorios):
        return False
    if not isinstance(equipamento["nome"], str):
        return False
    if not isinstance(equipamento["valor"], (int, float)):
        return False
    if not isinstance(equipamento["conclusao"], bool):
        return False
    if not isinstance(equipamento["historico"], list):
        return False
    return True


def carregar_equipamentos():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as arquivo:
            equipamentos = json.load(arquivo)
            if not isinstance(equipamentos, list):
                return []
            if not all(validar_equipamento(e) for e in equipamentos):
                return []
            return equipamentos
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def salvar_equipamentos(equipamentos):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as arquivo:
            json.dump(equipamentos, arquivo, indent=4, ensure_ascii=False)
        return True
    except OSError:
        return False


def formatar_moeda(valor):
    texto = f"{valor:,.2f}"
    texto = texto.replace(",", "_").replace(".", ",").replace("_", ".")
    return f"R$ {texto}"


def registrar_no_historico(equipamento, mensagem):
    carimbo = datetime.now().strftime("%d/%m/%Y %H:%M")
    equipamento["historico"].append(f"[{carimbo}] {mensagem}")


# ----------------------------------------------------------------------
# Configuracao da pagina e estilo
# ----------------------------------------------------------------------
st.set_page_config(
    page_title="EliasDev | Gestao de Equipamentos",
    page_icon="🛠️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    .eliasdev-banner {
        display: flex;
        align-items: center;
        gap: 0.9rem;
        padding: 1.1rem 1.4rem;
        border-radius: 14px;
        border: 1px solid rgba(128,128,128,0.18);
        background: linear-gradient(135deg, rgba(42,120,214,0.12), rgba(27,175,122,0.10));
        margin-bottom: 1.4rem;
    }
    .eliasdev-banner .logo {
        font-size: 2.1rem;
        line-height: 1;
    }
    .eliasdev-title {
        font-size: 1.65rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        background: linear-gradient(90deg, #2a78d6, #1baf7a);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0;
    }
    .eliasdev-subtitle {
        margin: 0;
        opacity: 0.75;
        font-size: 0.92rem;
    }
    .status-pill {
        display: inline-block;
        padding: 0.18rem 0.6rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
    }
    .status-pill.done { background: rgba(12,163,12,0.15); color: #0ca30c; }
    .status-pill.pending { background: rgba(250,178,25,0.18); color: #b3790a; }

    section[data-testid="stSidebar"] .stRadio label {
        font-size: 0.98rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------
# Estado da sessao
# ----------------------------------------------------------------------
if "equipamentos" not in st.session_state:
    st.session_state.equipamentos = carregar_equipamentos()

if "confirmar_exclusao" not in st.session_state:
    st.session_state.confirmar_exclusao = None


def persistir():
    salvar_equipamentos(st.session_state.equipamentos)


def dataframe_equipamentos(equipamentos):
    linhas = []
    for i, eq in enumerate(equipamentos):
        linhas.append(
            {
                "idx": i,
                "Nome": eq["nome"].strip(),
                "Valor": eq["valor"],
                "Status": STATUS_LABELS[eq["conclusao"]],
                "Alteracoes": len(eq["historico"]),
            }
        )
    return pd.DataFrame(linhas)


# ----------------------------------------------------------------------
# Cabecalho
# ----------------------------------------------------------------------
st.markdown(
    """
    <div class="eliasdev-banner">
        <div class="logo">🛠️</div>
        <div>
            <p class="eliasdev-title">EliasDev</p>
            <p class="eliasdev-subtitle">Painel de Gestao de Equipamentos Industriais</p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------
# Navegacao lateral
# ----------------------------------------------------------------------
with st.sidebar:
    st.markdown("### 🛠️ EliasDev")
    pagina = st.radio(
        "Navegacao",
        [
            "📊 Visao Geral",
            "📋 Equipamentos",
            "➕ Adicionar",
            "✏️ Atualizar / Excluir",
            "🔍 Buscar",
            "ℹ️ Sobre",
        ],
        label_visibility="collapsed",
    )
    st.divider()
    total_atual = len(st.session_state.equipamentos)
    st.caption(f"📦 {total_atual} equipamento(s) cadastrado(s)")
    st.caption(f"💾 Dados salvos em: `equipamentos.json`")

equipamentos = st.session_state.equipamentos

# ----------------------------------------------------------------------
# Pagina: Visao Geral
# ----------------------------------------------------------------------
if pagina == "📊 Visao Geral":
    if not equipamentos:
        st.info("Nenhum equipamento cadastrado ainda. Use a pagina **Adicionar** para comecar.")
    else:
        total = len(equipamentos)
        valor_total = sum(e["valor"] for e in equipamentos)
        concluidos = sum(1 for e in equipamentos if e["conclusao"])
        andamento = total - concluidos
        ticket_medio = valor_total / total if total else 0
        pct_concluido = (concluidos / total * 100) if total else 0

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            with st.container(border=True):
                st.metric("Total de equipamentos", total)
        with col2:
            with st.container(border=True):
                st.metric("Valor total", formatar_moeda(valor_total))
        with col3:
            with st.container(border=True):
                st.metric("Concluidos", concluidos, f"{pct_concluido:.0f}% do total")
        with col4:
            with st.container(border=True):
                st.metric("Valor medio", formatar_moeda(ticket_medio))

        st.write("")
        graf_col1, graf_col2 = st.columns([1, 1.4])

        with graf_col1:
            st.markdown("#### Status dos equipamentos")
            df_status = pd.DataFrame(
                {
                    "Status": ["Concluido", "Em andamento"],
                    "Quantidade": [concluidos, andamento],
                }
            )
            df_status = df_status[df_status["Quantidade"] > 0]
            fig_status = px.pie(
                df_status,
                names="Status",
                values="Quantidade",
                hole=0.62,
                color="Status",
                color_discrete_map=STATUS_COLORS,
            )
            fig_status.update_traces(
                textinfo="label+percent",
                textposition="outside",
                marker=dict(line=dict(color="rgba(0,0,0,0)", width=0)),
            )
            fig_status.update_layout(
                showlegend=True,
                legend=dict(orientation="h", yanchor="bottom", y=-0.15),
                margin=dict(t=10, b=10, l=10, r=10),
                annotations=[
                    dict(
                        text=f"<b>{pct_concluido:.0f}%</b><br><span style='font-size:0.75em'>concluido</span>",
                        x=0.5, y=0.5, showarrow=False, font=dict(size=18),
                    )
                ],
            )
            st.plotly_chart(fig_status, use_container_width=True, theme="streamlit")

        with graf_col2:
            st.markdown("#### Valor por equipamento")
            df_valor = dataframe_equipamentos(equipamentos).sort_values("Valor", ascending=True)
            fig_valor = px.bar(
                df_valor,
                x="Valor",
                y="Nome",
                orientation="h",
                text="Valor",
                color_discrete_sequence=[COLOR_PRIMARY],
            )
            fig_valor.update_traces(
                texttemplate="R$ %{x:,.2f}",
                textposition="outside",
                cliponaxis=False,
            )
            maior_valor = df_valor["Valor"].max()
            fig_valor.update_layout(
                margin=dict(t=10, b=10, l=10, r=40),
                xaxis_title="Valor (R$)",
                yaxis_title="",
                showlegend=False,
            )
            fig_valor.update_xaxes(range=[0, maior_valor * 1.28])
            st.plotly_chart(fig_valor, use_container_width=True, theme="streamlit")

        st.markdown("#### Equipamentos com mais alteracoes registradas")
        df_hist = dataframe_equipamentos(equipamentos).sort_values("Alteracoes", ascending=True)
        df_hist = df_hist[df_hist["Alteracoes"] > 0]
        if df_hist.empty:
            st.caption("Nenhum equipamento possui alteracoes registradas no historico ainda.")
        else:
            fig_hist = px.bar(
                df_hist,
                x="Alteracoes",
                y="Nome",
                orientation="h",
                color_discrete_sequence=[COLOR_SECONDARY],
            )
            fig_hist.update_layout(
                margin=dict(t=10, b=10, l=10, r=10),
                xaxis_title="Numero de alteracoes",
                yaxis_title="",
                showlegend=False,
            )
            fig_hist.update_xaxes(dtick=1)
            st.plotly_chart(fig_hist, use_container_width=True, theme="streamlit")

# ----------------------------------------------------------------------
# Pagina: Equipamentos (lista + filtros + exportacao)
# ----------------------------------------------------------------------
elif pagina == "📋 Equipamentos":
    st.markdown("### 📋 Equipamentos cadastrados")

    if not equipamentos:
        st.info("Nenhum equipamento cadastrado ainda.")
    else:
        filtro_col1, filtro_col2, filtro_col3 = st.columns([2, 1, 1])
        with filtro_col1:
            termo = st.text_input("Buscar por nome", placeholder="Digite parte do nome...")
        with filtro_col2:
            status_filtro = st.multiselect(
                "Status", ["Concluido", "Em andamento"], default=["Concluido", "Em andamento"]
            )
        with filtro_col3:
            ordenar_por = st.selectbox("Ordenar por", ["Nome", "Valor", "Alteracoes"])

        df = dataframe_equipamentos(equipamentos)
        if termo:
            df = df[df["Nome"].str.lower().str.contains(termo.strip().lower())]
        if status_filtro:
            df = df[df["Status"].isin(status_filtro)]
        df = df.sort_values(ordenar_por)

        st.dataframe(
            df.drop(columns=["idx"]).style.format({"Valor": lambda v: formatar_moeda(v)}),
            use_container_width=True,
            hide_index=True,
        )

        valor_filtrado = df["Valor"].sum()
        st.caption(f"Exibindo {len(df)} de {len(equipamentos)} equipamento(s) — total: {formatar_moeda(valor_filtrado)}")

        csv = df.drop(columns=["idx"]).to_csv(index=False).encode("utf-8")
        st.download_button("⬇️ Exportar CSV", csv, "equipamentos.csv", "text/csv")

        st.write("")
        st.markdown("#### Historico detalhado")
        for i, eq in enumerate(equipamentos):
            pill_class = "done" if eq["conclusao"] else "pending"
            pill_text = "Concluido" if eq["conclusao"] else "Em andamento"
            with st.expander(f"{eq['nome'].strip()} — {formatar_moeda(eq['valor'])}"):
                st.markdown(f"<span class='status-pill {pill_class}'>{pill_text}</span>", unsafe_allow_html=True)
                if eq["historico"]:
                    for item in eq["historico"]:
                        st.markdown(f"- {item}")
                else:
                    st.caption("Sem alteracoes registradas.")

# ----------------------------------------------------------------------
# Pagina: Adicionar
# ----------------------------------------------------------------------
elif pagina == "➕ Adicionar":
    st.markdown("### ➕ Adicionar novo equipamento")

    with st.form("form_adicionar", clear_on_submit=True):
        nome = st.text_input("Nome do equipamento")
        valor = st.number_input("Valor (R$)", min_value=0.0, step=10.0, format="%.2f")
        concluido = st.checkbox("Ja concluido?", value=False)
        enviado = st.form_submit_button("Adicionar equipamento", use_container_width=True)

    if enviado:
        if not nome.strip():
            st.error("Digite um nome valido para o equipamento.")
        else:
            novo = {
                "nome": nome.strip(),
                "valor": float(valor),
                "conclusao": bool(concluido),
                "historico": [],
            }
            registrar_no_historico(novo, "Equipamento cadastrado")
            st.session_state.equipamentos.append(novo)
            persistir()
            st.success(f"Equipamento '{nome.strip()}' adicionado com sucesso!")
            st.rerun()

# ----------------------------------------------------------------------
# Pagina: Atualizar / Excluir
# ----------------------------------------------------------------------
elif pagina == "✏️ Atualizar / Excluir":
    st.markdown("### ✏️ Atualizar ou excluir equipamento")

    if not equipamentos:
        st.info("Nenhum equipamento cadastrado ainda.")
    else:
        opcoes = [f"{i} — {e['nome'].strip()}" for i, e in enumerate(equipamentos)]
        escolha = st.selectbox("Selecione o equipamento", opcoes)
        idx = int(escolha.split(" — ")[0])
        eq = equipamentos[idx]

        with st.form("form_atualizar"):
            novo_nome = st.text_input("Nome", value=eq["nome"].strip())
            novo_valor = st.number_input(
                "Valor (R$)", min_value=0.0, step=10.0, format="%.2f", value=float(eq["valor"])
            )
            nova_conclusao = st.checkbox("Concluido", value=eq["conclusao"])
            salvar_click = st.form_submit_button("💾 Salvar alteracoes", use_container_width=True)

        if salvar_click:
            if not novo_nome.strip():
                st.error("Digite um nome valido para o equipamento.")
            else:
                if novo_nome.strip() != eq["nome"].strip():
                    registrar_no_historico(eq, f"Nome alterado de '{eq['nome'].strip()}' para '{novo_nome.strip()}'")
                    eq["nome"] = novo_nome.strip()
                if float(novo_valor) != eq["valor"]:
                    registrar_no_historico(eq, f"Valor alterado de {formatar_moeda(eq['valor'])} para {formatar_moeda(novo_valor)}")
                    eq["valor"] = float(novo_valor)
                if bool(nova_conclusao) != eq["conclusao"]:
                    texto_status = "concluido" if nova_conclusao else "em andamento"
                    registrar_no_historico(eq, f"Status alterado para {texto_status}")
                    eq["conclusao"] = bool(nova_conclusao)
                persistir()
                st.success("Equipamento atualizado com sucesso!")
                st.rerun()

        st.divider()
        st.markdown("#### 🗑️ Excluir equipamento")
        st.caption("Essa acao nao pode ser desfeita.")
        confirmar = st.checkbox(f"Confirmo que desejo excluir '{eq['nome'].strip()}'")
        if st.button("Excluir equipamento", type="primary", disabled=not confirmar):
            equipamentos.pop(idx)
            persistir()
            st.success("Equipamento excluido com sucesso!")
            st.rerun()

        if eq["historico"]:
            st.divider()
            st.markdown("#### Historico deste equipamento")
            for item in eq["historico"]:
                st.markdown(f"- {item}")

# ----------------------------------------------------------------------
# Pagina: Buscar
# ----------------------------------------------------------------------
elif pagina == "🔍 Buscar":
    st.markdown("### 🔍 Buscar equipamentos")

    if not equipamentos:
        st.info("Nenhum equipamento cadastrado ainda.")
    else:
        termo_busca = st.text_input("Digite o nome do equipamento", placeholder="Ex: capacete")
        if termo_busca:
            resultados = [e for e in equipamentos if termo_busca.strip().lower() in e["nome"].lower()]
            if not resultados:
                st.warning(f"Nenhum equipamento encontrado com o nome '{termo_busca}'.")
            else:
                st.success(f"{len(resultados)} equipamento(s) encontrado(s).")
                for eq in resultados:
                    pill_class = "done" if eq["conclusao"] else "pending"
                    pill_text = "Concluido" if eq["conclusao"] else "Em andamento"
                    with st.container(border=True):
                        c1, c2 = st.columns([3, 1])
                        with c1:
                            st.markdown(f"**{eq['nome'].strip()}**")
                            st.markdown(
                                f"<span class='status-pill {pill_class}'>{pill_text}</span>",
                                unsafe_allow_html=True,
                            )
                        with c2:
                            st.markdown(f"**{formatar_moeda(eq['valor'])}**")
        else:
            st.caption("Digite um termo acima para buscar.")

# ----------------------------------------------------------------------
# Pagina: Sobre
# ----------------------------------------------------------------------
elif pagina == "ℹ️ Sobre":
    st.markdown("### ℹ️ Sobre o projeto")
    with st.container(border=True):
        st.markdown(
            """
            **EliasDev** e um painel de gestao de equipamentos industriais desenvolvido
            por **Jose Elias Neto**, aluno do curso de Analise e Desenvolvimento de Sistemas.

            O sistema permite cadastrar, listar, atualizar, excluir e buscar equipamentos,
            alem de acompanhar estatisticas e o historico de alteracoes de cada item —
            com os dados persistidos em um arquivo JSON.

            Este dashboard foi construido em **Streamlit** + **Plotly**, reaproveitando a
            mesma camada de dados do sistema de linha de comando original do projeto.
            """
        )

import streamlit as st

# ================= CONFIGURAÇÃO DA PÁGINA =================
st.set_page_config(
    page_title="Escala de Caixa Interativa",
    page_icon="📅",
    layout="wide"
)

# ================= ESTILO CSS (VISUAL DA PLANILHA MODERNA) =================
st.markdown("""
<style>
    /* Fundo Escuro */
    .main { background-color: #0F172A; }
    
    /* Título do Dia (Verde como na sua foto) */
    .dia-header {
        background-color: #10B981;
        color: white;
        text-align: center;
        border-radius: 8px 8px 0 0;
        padding: 10px;
        font-weight: bold;
        font-size: 14px;
        text-transform: uppercase;
    }
    
    /* Bloco dos Turnos */
    .turno-container {
        background-color: #1E293B;
        border: 1px solid #334155;
        border-top: none;
        padding: 15px;
        margin-bottom: 20px;
        border-radius: 0 0 8px 8px;
    }

    /* Estilo das Tags Selecionadas */
    div[data-baseweb="tag"] {
        background-color: #6366F1 !important;
        border-radius: 4px !important;
    }

    /* Esconder o menu do Streamlit para parecer um App */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ================= GESTÃO DE COLABORADORES (MEMÓRIA) =================
# Nomes iniciais baseados no seu exemplo
if "colaboradores" not in st.session_state:
    st.session_state.colaboradores = [
        "Helen", "Rosangela", "Thalyson", "Gelbert", 
        "Victoria", "Roxana", "Pedro", "Giovana (Cosm)",
        "Vanderleia", "Nathalia C.", "Amanda (Cosm)"
    ]

# ================= BARRA LATERAL: GERENCIAR LISTA =================
with st.sidebar:
    st.header("👥 Gestão de Equipe")
    st.write("Adicione ou remova nomes que aparecerão na escala.")
    
    # Adicionar novo nome
    with st.expander("➕ Adicionar Nome", expanded=False):
        novo = st.text_input("Nome do Colaborador")
        if st.button("Salvar na Lista"):
            if novo and novo not in st.session_state.colaboradores:
                st.session_state.colaboradores.append(novo)
                st.rerun()
    
    # Remover nome
    with st.expander("🗑️ Remover Nome", expanded=False):
        remover = st.selectbox("Selecione para excluir:", ["-"] + st.session_state.colaboradores)
        if st.button("Confirmar Exclusão"):
            if remover != "-":
                st.session_state.colaboradores.remove(remover)
                st.rerun()
    
    st.markdown("---")
    st.caption("v1.0 - Sistema de Escala")

# ================= CORPO PRINCIPAL: QUADRO DE ESCALA =================
st.title("📅 Gestão de Escala - Caixa")
st.write("Selecione os nomes para cada turno nos blocos abaixo.")

# Definição dos Dias e Turnos (Baseado na sua planilha)
dias = ["SEGUNDA", "TERÇA", "QUARTA", "QUINTA", "SEXTA", "SÁBADO"]
turnos = ["🌅 1º TURNO", "🥪 ALMOÇO", "🌇 2º TURNO"]

# Criando as 6 colunas (uma para cada dia da semana)
cols = st.columns(len(dias))

for i, dia in enumerate(dias):
    with cols[i]:
        # Cabeçalho do Dia
        st.markdown(f'<div class="dia-header">{dia}</div>', unsafe_allow_html=True)
        
        # Área de seleção dos turnos
        with st.container():
            st.markdown('<div class="turno-container">', unsafe_allow_html=True)
            for turno in turnos:
                # O multiselect permite escolher os nomes da lista lateral
                st.multiselect(
                    label=turno,
                    options=st.session_state.colaboradores,
                    key=f"escala_{dia}_{turno}",
                    placeholder="Quem?"
                )
            st.markdown('</div>', unsafe_allow_html=True)

# ================= AÇÕES FINAIS =================
st.markdown("---")
col_f1, col_f2 = st.columns([5, 1])

with col_f2:
    if st.button("💾 Salvar Tudo"):
        st.toast("Escala salva com sucesso!", icon="✅")
        st.balloons()

st.info("💡 Os nomes que você seleciona em cada turno ficam salvos enquanto a aba estiver aberta. Se precisar adicionar alguém novo, use o menu lateral.")

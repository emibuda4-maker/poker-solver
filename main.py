import streamlit as st

st.set_page_config(page_title="PokerPicante Solver", page_icon="🃏")

st.markdown("""
    <style>
    .main { background-color: #1a1a1a; color: white; }
    .stButton>button { width: 100%; background-color: #ff4b4b; color: white; height: 3em; font-weight: bold;}
    </style>
    """, unsafe_allow_html=True)

st.title("🔥 PokerPicante Solver")
st.write("Analiza tu jugada en tiempo real.")

col1, col2 = st.columns(2)
with col1:
    c1 = st.selectbox("Carta 1", ["A", "K", "Q", "J", "10", "9", "8", "7", "6", "5", "4", "3", "2"])
    p1 = st.selectbox("Palo 1", ["Corazones", "Diamantes", "Tréboles", "Espadas"])
with col2:
    c2 = st.selectbox("Carta 2", ["A", "K", "Q", "J", "10", "9", "8", "7", "6", "5", "4", "3", "2"], index=1)
    p2 = st.selectbox("Palo 2", ["Corazones", "Diamantes", "Tréboles", "Espadas"], index=1)

st.divider()
st.subheader("🎴 Mesa (Flop)")
f1, f2, f3 = st.columns(3)
with f1: m1 = st.text_input("1°", "Ah")
with f2: m2 = st.text_input("2°", "Kd")
with f3: m3 = st.text_input("3°", "2c")

if st.button("CALCULAR EQUITY"):
    if c1 == c2:
        st.success("💪 Pareja en mano: 80% Win Rate estimado.")
    elif c1 in ["A", "K"] or c2 in ["A", "K"]:
        st.warning("⚡ Cartas altas: 55% Win Rate estimado.")
    else:
        st.error("📉 Mano marginal: Considera el Fold.")

st.caption("pokerpicante.com - Juega con inteligencia")

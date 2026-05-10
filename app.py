import streamlit as st
import base64
from datetime import date
import os

# 1. CONFIGURAÇÃO DA PÁGINA
st.set_page_config(
    page_title="Para Minha Mãe ❤️",
    page_icon="🌷",
    layout="centered"
)

# 2. ESTILIZAÇÃO CSS (PINTEREST STYLE)
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #ffd6e0, #fff1f5);
        font-family: 'sans-serif';
    }
    .main-box {
        background: rgba(255,255,255,0.25);
        backdrop-filter: blur(15px);
        padding: 30px;
        border-radius: 25px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
    h1, h2, h3, p {
        text-align: center;
        color: #5c3b47 !important;
    }
    .polaroid-frame {
        background: white;
        padding: 15px 15px 40px 15px;
        border-radius: 10px;
        box-shadow: 0 6px 15px rgba(0,0,0,0.2);
        margin-bottom: 20px;
    }
    .caption {
        text-align: center;
        color: #5c3b47;
        font-size: 18px;
        margin-top: 10px;
    }
</style>
""", unsafe_allow_html=True)

# 3. FUNÇÃO PARA MÚSICA (AUTOPLAY)
def autoplay_audio(file_path):
    if os.path.exists(file_path):
        with open(file_path, "rb") as f:
            data = f.read()
        b64 = base64.b64encode(data).decode()
        md = f"""
            <audio autoplay loop>
                <source src="data:audio/mp3;base64,{b64}" type="audio/mp3">
            </audio>
            """
        st.markdown(md, unsafe_allow_html=True)

        st.video("https://youtu.be/Rpcz4cdCPu4?list=RDRpcz4cdCPu4")

autoplay_audio("musica.mp3")

# 4. CÁLCULO DO CONTADOR
nascimento = date(2010, 10, 23)
hoje = date.today()
dias = (hoje - nascimento).days

# 5. FUNÇÃO PARA EXIBIR FOTOS (COM PROTEÇÃO CONTRA ERROS)
def exibir_polaroid(img_path, legenda, rotacao):

    st.markdown(
        f'''
        <div class="polaroid-frame"
        style="transform: rotate({rotacao}deg);">
        ''',
        unsafe_allow_html=True
    )

    try:
        st.image(img_path, use_container_width=True)

    except Exception:
        st.error(f"Não foi possível carregar a imagem!")

    st.markdown(
        f'''
        <p class="caption">{legenda}</p>
        </div>
        ''',
        unsafe_allow_html=True
    )

st.title("Para a Melhor Mãe do Mundo 🌷")

st.write("""
Esse pequeno app foi feito com todo meu amor.
Mãe, hoje é o seu dia, mas na verdade todos os dias são seus.
Você é a razão da minha força, o abraço que me acolhe, o sorriso que ilumina meus momentos mais difíceis.
Obrigada por cada gesto de amor, por cada palavra de apoio e por nunca desistir de mim.

Que este Dia das Mães seja apenas um reflexo do quanto você merece ser celebrada, admirada e amada.
Eu te amo infinitamente e sou grata por ter você como minha mãe. ❤️
""")

st.subheader("⌛ Tempo sendo minha mãe")
st.markdown(f"<h2>{dias} dias me amando incondicionalmente 💖</h2>", unsafe_allow_html=True)

st.divider()

st.subheader("Nossas Memórias 📸")

# Grid de Fotos
col1, col2, col3 = st.columns(3)

with col1:
    exibir_polaroid("https://i.imgur.com/3KBozYL.jpeg",
                     "Nosso sorriso favorito 💖", -2)

with col2:
    exibir_polaroid("https://i.imgur.com/upzqtYw.jpeg",
                     "Você é meu lugar seguro 🌷", 2)

with col3:
    exibir_polaroid("https://i.imgur.com/jDwuu8e.jpeg",
                     "Cada momento com você é um tesouro!!",1)
# Foto grande centralizada abaixo
exibir_polaroid("https://i.imgur.com/hpzMc4S.jpeg", "Eu e você contra o mundo ✨", 0)

st.markdown("</div>", unsafe_allow_html=True) # Fechamento da main-box
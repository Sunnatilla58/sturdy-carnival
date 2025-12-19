import streamlit as st
import random
import time

# Sahifa sozlamalari
st.set_page_config(page_title="Futbol Duel: 100 Ballik Turnir", layout="wide")

# Session State (Xotira)
if 'score_p1' not in st.session_state: st.session_state.score_p1 = 0
if 'score_p2' not in st.session_state: st.session_state.score_p2 = 0
if 'grade' not in st.session_state: st.session_state.grade = "1-sinf"
if 'game_over' not in st.session_state: st.session_state.game_over = False
if 'winner' not in st.session_state: st.session_state.winner = None

def get_common_task(grade):
    if grade == "1-sinf": return random.randint(2, 9), random.randint(2, 9)
    elif grade == "2-sinf": return random.randint(10, 50), random.randint(10, 50)
    elif grade == "3-sinf": return random.randint(50, 150), random.randint(50, 150)
    else: return random.randint(100, 500), random.randint(100, 500)

if 'common_task' not in st.session_state:
    st.session_state.common_task = get_common_task(st.session_state.grade)

# CSS - G'oliblik va mag'lubiyat dizayni
st.markdown("""
<style>
    .stApp { background-color: #1a472a; }
    .pitch {
        background: #2e7d32;
        background-image: repeating-linear-gradient(0deg, #388e3c, #388e3c 45px, #2e7d32 45px, #2e7d32 90px);
        border: 5px solid white; border-radius: 20px;
        height: 300px; width: 100%; position: relative; overflow: hidden;
    }
    .scoreboard { display: flex; justify-content: space-around; margin-bottom: 20px; }
    .player-panel {
        background: black; color: #00ff00; padding: 15px;
        border-radius: 15px; border: 3px solid gold;
        text-align: center; width: 45%;
    }
    .winner-box {
        background: gold; color: black; padding: 40px;
        border-radius: 20px; text-align: center;
        font-size: 50px; font-weight: bold; animation: pulse 1s infinite;
    }
    .loser-box {
        background: #333; color: white; padding: 40px;
        border-radius: 20px; text-align: center;
        font-size: 25px; border: 2px dashed gray;
    }
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.05); }
        100% { transform: scale(1); }
    }
</style>
""", unsafe_allow_html=True)

# G'olibni tekshirish
if st.session_state.score_p1 >= 100:
    st.session_state.game_over = True
    st.session_state.winner = "P1"
elif st.session_state.score_p2 >= 100:
    st.session_state.game_over = True
    st.session_state.winner = "P2"

# SIDEBAR
with st.sidebar:
    st.title("⚽ SOZLAMALAR")
    new_grade = st.radio("Sinfni tanlang:", ["1-sinf", "2-sinf", "3-sinf", "4-sinf"])
    if new_grade != st.session_state.grade:
        st.session_state.grade = new_grade
        st.session_state.score_p1 = 0
        st.session_state.score_p2 = 0
        st.session_state.game_over = False
        st.session_state.common_task = get_common_task(new_grade)
        st.rerun()

# O'YIN TUGAGAN HOLAT
if st.session_state.game_over:
    col_left, col_right = st.columns(2)
    
    with col_left:
        if st.session_state.winner == "P1":
            st.markdown('<div class="winner-box">GOOOOOL! 🏆<br>P1 G\'ALABA QOZONDI!</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="loser-box">Afsuski yutqizdingiz, keyingi safar omadingiz kelib qolar! 😔</div>', unsafe_allow_html=True)
            
    with col_right:
        if st.session_state.winner == "P2":
            st.markdown('<div class="winner-box">GOOOOOL! 🏆<br>P2 G\'ALABA QOZONDI!</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="loser-box">Afsuski yutqizdingiz, keyingi safar omadingiz kelib qolar! 😔</div>', unsafe_allow_html=True)
            
    if st.button("🔄 YANGI O'YIN BOSHLASH"):
        st.session_state.score_p1 = 0
        st.session_state.score_p2 = 0
        st.session_state.game_over = False
        st.session_state.common_task = get_common_task(st.session_state.grade)
        st.rerun()

# O'YIN DAVOM ETAYOTGAN HOLAT
else:
    # Scoreboard
    st.markdown(f"""
    <div class="scoreboard">
        <div class="player-panel"><h3>PLAYER 1</h3><span style="font-size:30px;">🏆 {st.session_state.score_p1} / 100</span></div>
        <div class="player-panel"><h3>PLAYER 2</h3><span style="font-size:30px;">🏆 {st.session_state.score_p2} / 100</span></div>
    </div>
    """, unsafe_allow_html=True)

    # Stadion
    st.markdown("""<div class="pitch"><div style="border:5px solid white; width:250px; height:130px; margin:0 auto; border-top:none;"></div>
    <div style="font-size:60px; text-align:center;">🧍‍♂️</div></div>""", unsafe_allow_html=True)

    n1, n2 = st.session_state.common_task
    st.markdown(f"<h1 style='text-align: center; color: white;'>{n1} + {n2} = ?</h1>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        with st.form(key='p1_form', clear_on_submit=True):
            ans1 = st.text_input("P1 Javobi:")
            if st.form_submit_button("ZARBA (P1) 🚀"):
                if ans1.isdigit() and int(ans1) == (n1 + n2):
                    st.session_state.score_p1 += 10
                    st.session_state.common_task = get_common_task(st.session_state.grade)
                    st.rerun()

    with col2:
        with st.form(key='p2_form', clear_on_submit=True):
            ans2 = st.text_input("P2 Javobi:")
            if st.form_submit_button("ZARBA (P2) 🚀"):
                if ans2.isdigit() and int(ans2) == (n1 + n2):
                    st.session_state.score_p2 += 10
                    st.session_state.common_task = get_common_task(st.session_state.grade)
                    st.rerun()
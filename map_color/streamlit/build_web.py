import streamlit as st
from streamlit_folium import st_folium
import streamlit.components.v1 as components
import folium

# --- CSS חכם עם אנימציות ---
modern_style = """
    <style>
    /* מסתיר את הטקסט "Press Enter to apply" */
    div[data-baseweb="input"] > div > div:nth-child(2) {
        display: none !important;
    }

    /* מסתיר placeholder אחרי שמתחילים לכתוב */
    input::placeholder {
        color: #888;
        transition: opacity 0.3s ease;
    }
    input:focus::placeholder {
        opacity: 0;
    }
    input:not(:placeholder-shown)::placeholder {
        opacity: 0;
    }

    /* כרטיסים */
    .card {
        background-color: var(--secondary-background-color);
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.4);
        margin-bottom: 20px;

        /* אנימציית Fade In */
        opacity: 0;
        transform: translateY(15px);
        animation: fadeInUp 0.6s forwards;
    }

    @keyframes fadeInUp {
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* כפתור */
    button[kind="primary"] {
        border-radius: 10px !important;
        font-weight: bold !important;
        background-color: #0078ff !important;
        transition: all 0.3s ease !important;
    }

    button[kind="primary"]:hover {
        background-color: #005fcc !important;
        transform: scale(1.05);
        box-shadow: 0 4px 10px rgba(0,120,255,0.4);
    }
    </style>
"""
st.markdown(modern_style, unsafe_allow_html=True)

# --- כותרות ---
st.markdown("<h1 style='text-align: center;'>🎯 מפת זכאות הנחות רב קו</h1>", unsafe_allow_html=True)
st.markdown("<h5 style='text-align: center;'>📍 גלה אם אתה זכאי להנחה ברב קו לפי מיקום המגורים שלך<br>🟢 זכאי מלא | 🟠 זכאי חלקית | 🔴 לא זכאי<br>💡 פשוט חפש את העיר או הישוב שלך ותראה את הסטטוס שלך</h5>", unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])

with col1:
    search_query = st.text_input(
        "",  # אין label -> רק placeholder
        placeholder="🔎 הכנס מיקום או עיר...",
        label_visibility = "collapsed"
    )

with col2:
    get_loc = st.button("📍 קבל מיקום נוכחי", use_container_width=True)
    if get_loc:
        st.success("המיקום הנוכחי יתקבל כאן בהמשך")

# st.markdown('</div>', unsafe_allow_html=True)

# --- כרטיס מפה ---
# st.markdown('<div class="card">', unsafe_allow_html=True)

m = folium.Map(location=[31.5, 34.8], zoom_start=8)
st_folium(m, width=700, height=500)

st.markdown('</div>', unsafe_allow_html=True)



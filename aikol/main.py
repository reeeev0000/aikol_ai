import streamlit as st
import google.generativeai as genai
from PIL import Image
import io
import json

# Конфигурация страницы
st.set_page_config(page_title="NEURAL BIO-LAB", page_icon="🧪", layout="wide")

# Новый "Лабораторный" CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;500;700&family=Syncopate:wght@400;700&display=swap');

    /* Основной фон - эффект сетки (grid) */
    .stApp {
        background-color: #050505;
        background-image: 
            linear-gradient(rgba(0, 255, 170, 0.05) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0, 255, 170, 0.05) 1px, transparent 1px);
        background-size: 30px 30px;
        color: #e0e0e0;
        font-family: 'Space Grotesk', sans-serif;
    }

    /* Заголовок в стиле терминала */
    .nebula-header {
        font-family: 'Syncopate', sans-serif;
        font-size: 3rem;
        font-weight: 700;
        color: #00ffaa;
        text-transform: uppercase;
        letter-spacing: 10px;
        text-align: center;
        margin: 2rem 0;
        text-shadow: 0 0 20px rgba(0, 255, 170, 0.5);
    }

    /* Информационные контейнеры */
    .bio-panel {
        background: rgba(10, 15, 15, 0.9);
        border-left: 4px solid #00ffaa;
        border-right: 1px solid rgba(0, 255, 170, 0.2);
        border-top: 1px solid rgba(0, 255, 170, 0.2);
        border-bottom: 1px solid rgba(0, 255, 170, 0.2);
        padding: 25px;
        border-radius: 4px;
        position: relative;
        overflow: hidden;
    }

    .bio-panel::before {
        content: "SCAN_DATA_v2.0";
        position: absolute;
        top: 5px;
        right: 10px;
        font-size: 10px;
        color: #00ffaa;
        opacity: 0.4;
    }

    /* Кнопка запуска */
    .stButton > button {
        width: 100%;
        background: transparent;
        border: 2px solid #00ffaa;
        color: #00ffaa;
        padding: 15px;
        font-family: 'Syncopate', sans-serif;
        font-size: 0.9rem;
        transition: all 0.3s;
        cursor: pointer;
        margin-top: 20px;
    }

    .stButton > button:hover {
        background: #00ffaa;
        color: #000;
        box-shadow: 0 0 40px rgba(0, 255, 170, 0.6);
    }

    /* Теги характеристик */
    .spec-tag {
        display: inline-block;
        background: rgba(0, 255, 170, 0.1);
        border: 1px solid #00ffaa;
        padding: 4px 12px;
        border-radius: 20px;
        margin: 5px;
        font-size: 0.85rem;
        color: #00ffaa;
    }

    /* Дизайн загрузчика */
    .stFileUploader {
        border: 1px dashed #00ffaa !important;
        padding: 20px;
        background: rgba(0, 255, 170, 0.02);
    }

    .status-alert {
        color: #ff3e3e;
        border: 1px solid #ff3e3e;
        padding: 10px;
        text-align: center;
        font-size: 0.8rem;
        text-transform: uppercase;
        margin-top: 50px;
    }
</style>
""", unsafe_allow_html=True)

# Заголовок
st.markdown('<div class="nebula-header">Neural Bio-Lab</div>', unsafe_allow_html=True)
st.markdown(
    '<p style="text-align:center; letter-spacing:3px; color:#00ffaa; opacity:0.7; margin-top:-20px;">EXPERIMENTAL RECOGNITION SYSTEM</p>',
    unsafe_allow_html=True)

# Сетка интерфейса
col_main, col_side = st.columns([2, 1], gap="medium")

with col_side:
    st.markdown('<p style="color:#00ffaa; font-weight:700;">[1] INPUT_SOURCE</p>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("", type=["jpg", "jpeg", "png"])

    if uploaded_file:
        img = Image.open(uploaded_file)
        st.image(img, use_container_width=True)
        analyze_btn = st.button("EXECUTE ANALYSIS")
    else:
        st.info("Ожидание загрузки визуального образца...")

with col_main:
    st.markdown('<p style="color:#00ffaa; font-weight:700;">[2] ANALYTICAL_MATRIX</p>', unsafe_allow_html=True)

    if uploaded_file and 'analyze_btn' in locals() and analyze_btn:
        with st.spinner("Decoding biological patterns..."):
            try:
                # Инициализация ИИ (Ваш ключ)
                API_KEY = "AIzaSyAuYFgGFNldpw62fozJ8eXxJpSU1eei664"
                genai.configure(api_key=API_KEY)
                model = genai.GenerativeModel('models/gemini-2.5-flash')  # Обновил на актуальную стабильную версию

                prompt = """
                Анализируй как ИИ-биолог. Верни JSON:
                {
                  "title": "Название (RU/LATIN)",
                  "specs": ["параметр1", "параметр2", "параметр3"],
                  "safety": "Статус безопасности",
                  "habitat": "Регион обитания",
                  "description": "Краткое описание (1-2 предложения)"
                }
                """

                response = model.generate_content([prompt, img])
                clean_json = response.text.replace("```json", "").replace("```", "").strip()
                data = json.loads(clean_json)

                # Вывод данных в новом стиле
                st.markdown(f"""
                <div class="bio-panel">
                    <h2 style="color:#00ffaa; margin-top:0;">{data['title']}</h2>
                    <p style="color:#94a3b8; font-style:italic;">{data['description']}</p>
                    <hr style="border-color:rgba(0,255,170,0.1)">
                    <div style="margin-bottom:20px;">
                        <span style="color:#00ffaa; font-size:0.8rem; display:block; margin-bottom:10px;">ХАРАКТЕРИСТИКИ:</span>
                        {' '.join([f'<span class="spec-tag">{s}</span>' for s in data['specs']])}
                    </div>
                    <div style="display:grid; grid-template-columns: 1fr 1fr; gap: 20px;">
                        <div>
                            <span style="color:#00ffaa; font-size:0.8rem; display:block;">ЛОКАЦИЯ:</span>
                            <span style="font-size:1.1rem;">{data['habitat']}</span>
                        </div>
                        <div>
                            <span style="color:#00ffaa; font-size:0.8rem; display:block;">СТАТУС:</span>
                            <span style="font-size:1.1rem;">{data['safety']}</span>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                st.success("Сканирование завершено успешно.")

            except Exception as e:
                st.error(f"SYSTEM_ERROR: {e}")
    else:
        # Плейсхолдер при отсутствии анализа
        st.markdown("""
        <div style="border: 1px solid rgba(0,255,170,0.1); height: 300px; display: flex; align-items: center; justify-content: center; color: rgba(0,255,170,0.2);">
            [ SYSTEM IDLE - WAITING FOR DATA ]
        </div>
        """, unsafe_allow_html=True)

# Предупреждение внизу
st.markdown("""
    <div class="status-alert">
        ВНИМАНИЕ: Результаты генерируются нейронной сетью. Использовать только в ознакомительных целях. 
        Риск ошибки: 0.1-5%. Консультация с биологом обязательна.
    </div>
""", unsafe_allow_html=True)
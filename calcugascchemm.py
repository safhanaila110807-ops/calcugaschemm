import streamlit as st
import streamlit.components.v1 as components
import numpy as np
import pandas as pd
import time

# ====================================
# PAGE CONFIG
# ====================================
st.set_page_config(
    page_title="Kalkulator Gas Ideal",
    page_icon="🧪",
    layout="wide"
)

# ====================================
# CSS MODERN UI
# ====================================
st.markdown(
    """
    <style>
        .stApp {
            background: linear-gradient(-45deg, #0f172a, #1e3a8a, #6d28d9, #0ea5e9);
            background-size: 400% 400%;
            animation: gradientBG 16s ease infinite;
        }

        @keyframes gradientBG {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        /* Hide sidebar */
        [data-testid="stSidebar"] {
            display: none;
        }

        /* Main container look */
        .block-container {
            padding-top: 1.2rem;
            padding-bottom: 2rem;
            max-width: 1200px;
        }

        /* Glass card */
        .glass-card {
            background: rgba(255, 255, 255, 0.14);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border: 1px solid rgba(255, 255, 255, 0.18);
            border-radius: 24px;
            padding: 22px;
            box-shadow: 0 12px 35px rgba(0, 0, 0, 0.20);
        }

        h1, h2, h3, h4, p, label, div, span {
            color: white !important;
        }

        /* Button */
        .stButton > button {
            width: 100%;
            border: none;
            border-radius: 14px;
            padding: 0.7rem 1rem;
            font-weight: 700;
            color: white;
            background: linear-gradient(90deg, #06b6d4, #2563eb);
            box-shadow: 0 8px 20px rgba(0, 0, 0, 0.20);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }

        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 12px 24px rgba(0, 0, 0, 0.26);
        }

        /* Radio menu centered */
        div[data-testid="stRadio"] > label {
            display: none;
        }

        div[data-testid="stRadio"] div[role="radiogroup"] {
            flex-wrap: wrap;
            justify-content: center;
            gap: 0.4rem;
            padding: 10px 12px;
            border-radius: 18px;
            background: rgba(255,255,255,0.12);
            border: 1px solid rgba(255,255,255,0.16);
            backdrop-filter: blur(10px);
        }

        div[data-testid="stRadio"] label {
            border-radius: 999px;
            padding: 0.15rem 0.55rem;
        }

        /* Inputs */
        .stSelectbox, .stNumberInput, .stTextInput {
            background: rgba(255,255,255,0.10);
            border-radius: 16px;
        }

        /* Textareas / markdown */
        .stMarkdown a {
            color: #bfdbfe !important;
        }

        /* Floating bubbles background */
        .bubble {
            position: fixed;
            border-radius: 50%;
            background: rgba(255,255,255,0.09);
            filter: blur(0.5px);
            z-index: -1;
            animation: floatUp linear infinite;
        }

        @keyframes floatUp {
            from { transform: translateY(110vh) scale(0.8); opacity: 0; }
            10% { opacity: 1; }
            to { transform: translateY(-20vh) scale(1.2); opacity: 0; }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Floating bubbles
st.markdown(
    """
    <div class="bubble" style="left:4%; width:18px; height:18px; animation-duration:18s; animation-delay:0s;"></div>
    <div class="bubble" style="left:12%; width:26px; height:26px; animation-duration:22s; animation-delay:2s;"></div>
    <div class="bubble" style="left:24%; width:12px; height:12px; animation-duration:16s; animation-delay:4s;"></div>
    <div class="bubble" style="left:41%; width:34px; height:34px; animation-duration:24s; animation-delay:1s;"></div>
    <div class="bubble" style="left:58%; width:16px; height:16px; animation-duration:20s; animation-delay:3s;"></div>
    <div class="bubble" style="left:71%; width:22px; height:22px; animation-duration:19s; animation-delay:5s;"></div>
    <div class="bubble" style="left:84%; width:14px; height:14px; animation-duration:21s; animation-delay:6s;"></div>
    <div class="bubble" style="left:93%; width:30px; height:30px; animation-duration:25s; animation-delay:2s;"></div>
    """,
    unsafe_allow_html=True,
)

# ====================================
# HEADER
# ====================================
st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
st.title("🧪 Kalkulator Gas Ideal")
st.caption("Hukum Gas + Studi Kasus + Regresi Linear")
st.markdown("</div>", unsafe_allow_html=True)

st.markdown("")

# ====================================
# HELPERS
# ====================================
def kalkulator_samping():
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("### 🧮 Kalkulator Cepat")

    angka1 = st.number_input("Angka 1", key="k1")
    operasi = st.selectbox("Operasi", ["+", "-", "×", "÷"], key="op")
    angka2 = st.number_input("Angka 2", key="k2")

    if operasi == "+":
        hasil = angka1 + angka2
    elif operasi == "-":
        hasil = angka1 - angka2
    elif operasi == "×":
        hasil = angka1 * angka2
    else:
        hasil = angka1 / angka2 if angka2 != 0 else "Error"

    st.success(f"Hasil = {hasil}")

    st.markdown("---")
    st.markdown("### 🌡️ Konverter Suhu")

    suhu = st.number_input("Nilai Suhu", key="suhu")
    dari = st.selectbox("Dari", ["Celsius", "Kelvin", "Fahrenheit"], key="dari")
    ke = st.selectbox("Ke", ["Celsius", "Kelvin", "Fahrenheit"], key="ke")

    hasil_suhu = suhu

    if dari == "Celsius":
        if ke == "Kelvin":
            hasil_suhu = suhu + 273
        elif ke == "Fahrenheit":
            hasil_suhu = (suhu * 9 / 5) + 32
    elif dari == "Kelvin":
        if ke == "Celsius":
            hasil_suhu = suhu - 273
        elif ke == "Fahrenheit":
            hasil_suhu = (suhu - 273) * 9 / 5 + 32
    elif dari == "Fahrenheit":
        if ke == "Celsius":
            hasil_suhu = (suhu - 32) * 5 / 9
        elif ke == "Kelvin":
            hasil_suhu = (suhu - 32) * 5 / 9 + 273

    st.info(f"Hasil = {hasil_suhu:.2f} {ke}")
    st.markdown("</div>", unsafe_allow_html=True)

def safe_ratio(num, den):
    if den == 0:
        raise ZeroDivisionError
    return num / den

# ====================================
# MENU NAVBAR
# ====================================
menu = st.radio(
    "",
    [
        "🏠 Home",
        "🧪 Studi Kasus",
        "📘 Hukum Boyle",
        "📘 Hukum Charles",
        "📘 Hukum Gay-Lussac",
        "⚗️ Gas Ideal",
        "📈 Regresi Linear",
        "ℹ️ Tentang Aplikasi",
        "📬 Kotak Saran",
    ],
    horizontal=True,
    label_visibility="collapsed",
)

# ====================================
# HOME
# ====================================
if menu == "🏠 Home":
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("👋 Selamat Datang")
    st.markdown(
        """
        ### 🔬 Fitur:
        - Studi Kasus
        - Quiz Hukum Gas
        - Hukum Boyle
        - Hukum Charles
        - Hukum Gay-Lussac
        - Gas Ideal
        - Regresi Linear
        - Tentang Aplikasi
        - Kotak Saran
        """
    )
    st.balloons()
    st.markdown("</div>", unsafe_allow_html=True)

# ====================================
# STUDI KASUS
# ====================================
elif menu == "🧪 Studi Kasus":
    kiri, kanan = st.columns([3, 1])

    with kiri:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)

        pilihan = st.selectbox(
            "Pilih Studi Kasus",
            ["Simulasi Massa Jenis Gas", "Quiz Hukum Gas"],
        )

        if pilihan == "Simulasi Massa Jenis Gas":
            st.markdown("## Simulasi Gas Ideal Interaktif")
            st.write(
                """
                Aplikasi ini menghitung massa jenis gas menggunakan persamaan gas ideal.
                Pengguna dapat mengubah tekanan, suhu, dan bobot molekul gas.
                """
            )

            st.subheader("Input Variabel")
            P = st.slider("Tekanan Gas (atm)", 0.1, 10.0, 2.0, 0.1)
            T = st.slider("Suhu Gas (K)", 100, 1000, 298)
            n = st.number_input("Bobot Molekul Gas (g/mol)", value=32.0)
            R = 0.082

            kecepatan = max(0.5, 8 - (T / 150))

            st.info(
                f"Tekanan = {P} atm\n\nSuhu = {T} K\n\nBobot Molekul = {n} g/mol\n\nSemakin tinggi suhu, partikel bergerak semakin cepat."
            )

            html_code = f"""
            <!DOCTYPE html>
            <html>
            <head>
            <style>
                body {{
                    margin: 0;
                    overflow: hidden;
                    background: transparent;
                }}
                .kotak {{
                    width: 100%;
                    height: 420px;
                    position: relative;
                    overflow: hidden;
                    border-radius: 20px;
                    background: radial-gradient(circle, #1e3a8a, #020617);
                    border: 2px solid cyan;
                    box-shadow: 0px 0px 25px rgba(0,255,255,0.4);
                }}
                .bola {{
                    width: 18px;
                    height: 18px;
                    position: absolute;
                    border-radius: 50%;
                    background: cyan;
                    box-shadow: 0 0 15px cyan, 0 0 30px cyan;
                }}
                .b1 {{ animation: gerak1 {kecepatan}s linear infinite alternate; }}
                .b2 {{ animation: gerak2 {kecepatan*0.8}s linear infinite alternate; }}
                .b3 {{ animation: gerak3 {kecepatan*1.2}s linear infinite alternate; }}
                .b4 {{ animation: gerak4 {kecepatan*0.6}s linear infinite alternate; }}

                @keyframes gerak1 {{
                    from {{ transform: translate(0px,0px); }}
                    to {{ transform: translate(320px,240px); }}
                }}
                @keyframes gerak2 {{
                    from {{ transform: translate(0px,200px); }}
                    to {{ transform: translate(280px,-60px); }}
                }}
                @keyframes gerak3 {{
                    from {{ transform: translate(150px,0px); }}
                    to {{ transform: translate(-120px,250px); }}
                }}
                @keyframes gerak4 {{
                    0% {{ transform: translate(0px,0px); }}
                    25% {{ transform: translate(220px,50px); }}
                    50% {{ transform: translate(100px,220px); }}
                    75% {{ transform: translate(260px,130px); }}
                    100% {{ transform: translate(50px,260px); }}
                }}
            </style>
            </head>
            <body>
                <div class="kotak">
                    <div class="bola b1" style="left:20px; top:20px;"></div>
                    <div class="bola b2" style="left:80px; top:100px;"></div>
                    <div class="bola b3" style="left:180px; top:150px;"></div>
                    <div class="bola b4" style="left:300px; top:80px;"></div>
                    <div class="bola b1" style="left:400px; top:200px;"></div>
                    <div class="bola b2" style="left:520px; top:140px;"></div>
                    <div class="bola b3" style="left:620px; top:240px;"></div>
                    <div class="bola b4" style="left:700px; top:100px;"></div>
                </div>
            </body>
            </html>
            """

            st.subheader("🌌 Simulasi Pergerakan Partikel")
            components.html(html_code, height=430)

            st.subheader("Persamaan Gas Ideal")
            st.latex(r"PV=nRT")
            st.write("Untuk mencari massa jenis gas:")
            st.latex(r"\rho=\frac{Pn}{RT}")

            hasil = (P * n) / (R * T)

            st.subheader("Langkah Perhitungan")
            st.latex(rf"\rho=\frac{{({P})({n})}}{{({R})({T})}}")

            if st.button("✨ Tampilkan Hasil"):
                with st.spinner("Menghitung massa jenis gas..."):
                    progress = st.progress(0)
                    for i in range(100):
                        time.sleep(0.01)
                        progress.progress(i + 1)

                st.success("Perhitungan berhasil ✨!")
                st.balloons()

                st.markdown(
                    f"""
                    <div style="
                        background: linear-gradient(to right, #BFEFFF, #87CEFA);
                        padding: 30px;
                        border-radius: 20px;
                        color: black;
                        box-shadow: 0px 0px 25px rgba(137,207,240,0.6);
                    ">
                        <h1 style="text-align:center; font-size:40px;">Massa Jenis Gas</h1>
                        <hr>
                        <h2 style="text-align:center; font-size:35px;">{hasil:.2f} g/mL</h2>
                        <br>
                        <h3>Kesimpulan</h3>
                        <p style="font-size:20px; line-height:1.8; color:black;">
                            Dengan:<br>
                            • tekanan = {P} atm<br>
                            • suhu = {T} K<br>
                            • Bobot Molekul = {n} g/mol<br><br>
                            Maka massa jenis gas adalah:
                            <b>{hasil:.2f} g/mL</b>
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            assert hasil > 0, "Hasil tidak boleh negatif"

        else:
            st.markdown("## 📝 Quiz Hukum Gas")
            st.write("Jawab pertanyaan berikut untuk menguji pemahamanmu tentang hukum-hukum gas.")

            if "soal" not in st.session_state:
                st.session_state.soal = 1
            if "skor" not in st.session_state:
                st.session_state.skor = 0

            st.progress((st.session_state.soal - 1) / 10)

            # SOAL 1
            if st.session_state.soal == 1:
                jawaban = st.radio(
                    "1. Hukum Boyle menyatakan hubungan antara...",
                    ["Tekanan dan Volume", "Volume dan Suhu", "Tekanan dan Suhu", "Mol dan Volume"],
                    index=None,
                )
                if st.button("➡️ Berikutnya"):
                    if jawaban == "Tekanan dan Volume":
                        st.session_state.skor += 10
                    st.session_state.soal = 2
                    st.rerun()

            # SOAL 2
            elif st.session_state.soal == 2:
                jawaban = st.radio(
                    "2. Jika suhu gas meningkat pada tekanan tetap maka volumenya...",
                    ["Tetap", "Menurun", "Meningkat", "Menjadi nol"],
                    index=None,
                )
                if st.button("➡️ Berikutnya"):
                    if jawaban == "Meningkat":
                        st.session_state.skor += 10
                    st.session_state.soal = 3
                    st.rerun()

            # SOAL 3
            elif st.session_state.soal == 3:
                jawaban = st.radio(
                    "3. Hukum Gay-Lussac menjelaskan hubungan antara...",
                    ["Tekanan dan Suhu", "Volume dan Suhu", "Volume dan Mol", "Massa dan Volume"],
                    index=None,
                )
                if st.button("➡️ Berikutnya"):
                    if jawaban == "Tekanan dan Suhu":
                        st.session_state.skor += 10
                    st.session_state.soal = 4
                    st.rerun()

            # SOAL 4
            elif st.session_state.soal == 4:
                jawaban = st.radio(
                    "4. Satuan suhu dalam hukum gas adalah...",
                    ["Celcius", "Kelvin", "Fahrenheit", "Rankine"],
                    index=None,
                )
                if st.button("➡️ Berikutnya"):
                    if jawaban == "Kelvin":
                        st.session_state.skor += 10
                    st.session_state.soal = 5
                    st.rerun()

            # SOAL 5
            elif st.session_state.soal == 5:
                jawaban = st.radio(
                    "5. Persamaan gas ideal adalah...",
                    ["PV = nRT", "P = m/V", "F = ma", "V = IR"],
                    index=None,
                )
                if st.button("➡️ Berikutnya"):
                    if jawaban == "PV = nRT":
                        st.session_state.skor += 10
                    st.session_state.soal = 6
                    st.rerun()

            # SOAL 6
            elif st.session_state.soal == 6:
                jawaban = st.number_input(
                    "6. P1=2 atm, V1=4 L, P2=4 atm. Berapa V2?",
                    value=0.0,
                    format="%.3f",
                )
                if st.button("➡️ Berikutnya"):
                    if abs(jawaban - 2) < 0.01:
                        st.session_state.skor += 10
                    st.session_state.soal = 7
                    st.rerun()

            # SOAL 7
            elif st.session_state.soal == 7:
                jawaban = st.number_input(
                    "7. V1=2 L, T1=300 K, T2=450 K. Berapa V2?",
                    value=0.0,
                    format="%.3f",
                )
                if st.button("➡️ Berikutnya"):
                    if abs(jawaban - 3) < 0.01:
                        st.session_state.skor += 10
                    st.session_state.soal = 8
                    st.rerun()

            # SOAL 8
            elif st.session_state.soal == 8:
                jawaban = st.number_input(
                    "8. P1=1 atm, T1=300 K, T2=600 K. Berapa P2?",
                    value=0.0,
                    format="%.3f",
                )
                if st.button("➡️ Berikutnya"):
                    if abs(jawaban - 2) < 0.01:
                        st.session_state.skor += 10
                    st.session_state.soal = 9
                    st.rerun()

            # SOAL 9
            elif st.session_state.soal == 9:
                jawaban = st.number_input(
                    "9. P=1 atm, V=24,63 L, T=300 K, R=0,0821. Berapa n?",
                    value=0.0,
                    format="%.3f",
                )
                if st.button("➡️ Berikutnya"):
                    if abs(jawaban - 1) < 0.05:
                        st.session_state.skor += 10
                    st.session_state.soal = 10
                    st.rerun()

            # SOAL 10
            elif st.session_state.soal == 10:
                jawaban = st.number_input(
                    "10. P=2 atm, V=10 L, n=1 mol, R=0,0821. Berapa T?",
                    value=0.0,
                    format="%.3f",
                )
                if st.button("🏁 Selesai"):
                    if abs(jawaban - 243.61) < 0.1:
                        st.session_state.skor += 10
                    st.session_state.soal = 11
                    st.rerun()

            # HASIL AKHIR
            elif st.session_state.soal == 11:
                st.balloons()
                st.subheader("🏆 Hasil Quiz")
                st.success(f"Skor Akhir Anda = {st.session_state.skor}/100")

                if st.session_state.skor == 100:
                    st.success("🎉 Luar biasa! Semua jawaban benar.")
                elif st.session_state.skor >= 80:
                    st.info("👍 Sangat baik.")
                elif st.session_state.skor >= 60:
                    st.warning("🙂 Cukup baik.")
                else:
                    st.error("📚 Pelajari kembali materi hukum gas.")

                if st.button("🔄 Ulangi Quiz"):
                    st.session_state.soal = 1
                    st.session_state.skor = 0
                    st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

    with kanan:
        kalkulator_samping()

# ====================================
# BOYLE
# ====================================
elif menu == "📘 Hukum Boyle":
    kiri, kanan = st.columns([3, 1])
    with kiri:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("📘 Hukum Boyle")
        st.write(
            "Hukum Boyle menyatakan bahwa tekanan gas berbanding terbalik dengan volume gas, saat temperatur dan jumlah zat dijaga tetap konstan."
        )
        st.latex(r"PV = konstan")
        st.latex(r"P_1V_1=P_2V_2")

        dicari = st.selectbox("Pilih variabel yang dicari:", ["P1", "V1", "P2", "V2"])

        col1, col2 = st.columns(2)
        with col1:
            P1 = st.number_input("P1", value=0.0, disabled=(dicari == "P1"))
            V1 = st.number_input("V1", value=0.0, disabled=(dicari == "V1"))
        with col2:
            P2 = st.number_input("P2", value=0.0, disabled=(dicari == "P2"))
            V2 = st.number_input("V2", value=0.0, disabled=(dicari == "V2"))

        if st.button("Hitung"):
            try:
                if dicari == "P1":
                    hasil = safe_ratio(P2 * V2, V1)
                    st.success(f"P1 = {hasil:.3f}")
                    st.markdown("### Cara Kerja")
                    st.latex(r"P_1=\frac{P_2V_2}{V_1}")
                    st.latex(fr"P_1=\frac{{({P2})({V2})}}{{{V1}}}")
                    st.latex(fr"P_1={hasil:.3f}")

                elif dicari == "V1":
                    hasil = safe_ratio(P2 * V2, P1)
                    st.success(f"V1 = {hasil:.3f}")
                    st.markdown("### Cara Kerja")
                    st.latex(r"V_1=\frac{P_2V_2}{P_1}")
                    st.latex(fr"V_1=\frac{{({P2})({V2})}}{{{P1}}}")
                    st.latex(fr"V_1={hasil:.3f}")

                elif dicari == "P2":
                    hasil = safe_ratio(P1 * V1, V2)
                    st.success(f"P2 = {hasil:.3f}")
                    st.markdown("### Cara Kerja")
                    st.latex(r"P_2=\frac{P_1V_1}{V_2}")
                    st.latex(fr"P_2=\frac{{({P1})({V1})}}{{{V2}}}")
                    st.latex(fr"P_2={hasil:.3f}")

                elif dicari == "V2":
                    hasil = safe_ratio(P1 * V1, P2)
                    st.success(f"V2 = {hasil:.3f}")
                    st.markdown("### Cara Kerja")
                    st.latex(r"V_2=\frac{P_1V_1}{P_2}")
                    st.latex(fr"V_2=\frac{{({P1})({V1})}}{{{P2}}}")
                    st.latex(fr"V_2={hasil:.3f}")

            except ZeroDivisionError:
                st.error("Tidak boleh ada pembagi bernilai 0.")
        st.markdown("</div>", unsafe_allow_html=True)

    with kanan:
        kalkulator_samping()

# ====================================
# CHARLES
# ====================================
elif menu == "📘 Hukum Charles":
    kiri, kanan = st.columns([3, 1])
    with kiri:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("📘 Hukum Charles")
        st.write(
            "Hukum Charles menyatakan bahwa pada tekanan tetap, volume gas berbanding lurus dengan suhu mutlaknya."
        )
        st.latex(r"V \propto T")
        st.latex(r"\frac{V_1}{T_1}=\frac{V_2}{T_2}")

        dicari = st.selectbox("Pilih variabel yang dicari:", ["V1", "T1", "V2", "T2"])

        col1, col2 = st.columns(2)
        with col1:
            V1 = st.number_input("V1 (L)", value=0.0, disabled=(dicari == "V1"))
            T1 = st.number_input("T1 (K)", value=0.0, disabled=(dicari == "T1"))
        with col2:
            V2 = st.number_input("V2 (L)", value=0.0, disabled=(dicari == "V2"))
            T2 = st.number_input("T2 (K)", value=0.0, disabled=(dicari == "T2"))

        if st.button("Hitung"):
            try:
                if dicari == "V1":
                    hasil = safe_ratio(V2 * T1, T2)
                    st.success(f"V1 = {hasil:.3f} L")
                    st.markdown("### Cara Kerja")
                    st.latex(r"V_1=\frac{V_2T_1}{T_2}")
                    st.latex(fr"V_1=\frac{{({V2})({T1})}}{{{T2}}}")
                    st.latex(fr"V_1={hasil:.3f}\,L")

                elif dicari == "T1":
                    hasil = safe_ratio(V1 * T2, V2)
                    st.success(f"T1 = {hasil:.3f} K")
                    st.markdown("### Cara Kerja")
                    st.latex(r"T_1=\frac{V_1T_2}{V_2}")
                    st.latex(fr"T_1=\frac{{({V1})({T2})}}{{{V2}}}")
                    st.latex(fr"T_1={hasil:.3f}\,K")

                elif dicari == "V2":
                    hasil = safe_ratio(V1 * T2, T1)
                    st.success(f"V2 = {hasil:.3f} L")
                    st.markdown("### Cara Kerja")
                    st.latex(r"V_2=\frac{V_1T_2}{T_1}")
                    st.latex(fr"V_2=\frac{{({V1})({T2})}}{{{T1}}}")
                    st.latex(fr"V_2={hasil:.3f}\,L")

                elif dicari == "T2":
                    hasil = safe_ratio(V2 * T1, V1)
                    st.success(f"T2 = {hasil:.3f} K")
                    st.markdown("### Cara Kerja")
                    st.latex(r"T_2=\frac{V_2T_1}{V_1}")
                    st.latex(fr"T_2=\frac{{({V2})({T1})}}{{{V1}}}")
                    st.latex(fr"T_2={hasil:.3f}\,K")

            except ZeroDivisionError:
                st.error("Tidak boleh ada pembagi bernilai 0.")
        st.markdown("</div>", unsafe_allow_html=True)

    with kanan:
        kalkulator_samping()

# ====================================
# GAY-LUSSAC
# ====================================
elif menu == "📘 Hukum Gay-Lussac":
    kiri, kanan = st.columns([3, 1])
    with kiri:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("📘 Hukum Gay-Lussac")
        st.write(
            "Hukum Gay-Lussac menyatakan bahwa tekanan gas berbanding lurus dengan suhu mutlaknya saat volume tetap."
        )
        st.latex(r"P \propto T")
        st.latex(r"\frac{P_1}{T_1}=\frac{P_2}{T_2}")

        dicari = st.selectbox("Pilih variabel yang dicari:", ["P1", "T1", "P2", "T2"])

        col1, col2 = st.columns(2)
        with col1:
            P1 = st.number_input("P1 (atm)", value=0.0, disabled=(dicari == "P1"))
            T1 = st.number_input("T1 (K)", value=0.0, disabled=(dicari == "T1"))
        with col2:
            P2 = st.number_input("P2 (atm)", value=0.0, disabled=(dicari == "P2"))
            T2 = st.number_input("T2 (K)", value=0.0, disabled=(dicari == "T2"))

        if st.button("Hitung"):
            try:
                if dicari == "P1":
                    hasil = safe_ratio(P2 * T1, T2)
                    st.success(f"P1 = {hasil:.3f} atm")
                    st.markdown("### Cara Kerja")
                    st.latex(r"P_1=\frac{P_2T_1}{T_2}")
                    st.latex(fr"P_1=\frac{{({P2})({T1})}}{{{T2}}}")
                    st.latex(fr"P_1={hasil:.3f}\,\text{{atm}}")

                elif dicari == "T1":
                    hasil = safe_ratio(P1 * T2, P2)
                    st.success(f"T1 = {hasil:.3f} K")
                    st.markdown("### Cara Kerja")
                    st.latex(r"T_1=\frac{P_1T_2}{P_2}")
                    st.latex(fr"T_1=\frac{{({P1})({T2})}}{{{P2}}}")
                    st.latex(fr"T_1={hasil:.3f}\,\text{{K}}")

                elif dicari == "P2":
                    hasil = safe_ratio(P1 * T2, T1)
                    st.success(f"P2 = {hasil:.3f} atm")
                    st.markdown("### Cara Kerja")
                    st.latex(r"P_2=\frac{P_1T_2}{T_1}")
                    st.latex(fr"P_2=\frac{{({P1})({T2})}}{{{T1}}}")
                    st.latex(fr"P_2={hasil:.3f}\,\text{{atm}}")

                elif dicari == "T2":
                    hasil = safe_ratio(P2 * T1, P1)
                    st.success(f"T2 = {hasil:.3f} K")
                    st.markdown("### Cara Kerja")
                    st.latex(r"T_2=\frac{P_2T_1}{P_1}")
                    st.latex(fr"T_2=\frac{{({P2})({T1})}}{{{P1}}}")
                    st.latex(fr"T_2={hasil:.3f}\,\text{{K}}")

            except ZeroDivisionError:
                st.error("Tidak boleh ada pembagi bernilai 0.")
        st.markdown("</div>", unsafe_allow_html=True)

    with kanan:
        kalkulator_samping()

# ====================================
# GAS IDEAL
# ====================================
elif menu == "⚗️ Gas Ideal":
    kiri, kanan = st.columns([3, 1])
    with kiri:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("📘 Persamaan Gas Ideal")
        st.write(
            """
            Gas ideal menjelaskan hubungan antara tekanan (P), volume (V),
            jumlah mol (n), dan suhu (T).
            """
        )
        st.latex(r"PV=nRT")
        R = 0.0821

        dicari = st.selectbox("Pilih variabel yang dicari:", ["P", "V", "n", "T"])

        col1, col2 = st.columns(2)
        with col1:
            P = st.number_input("Tekanan (atm)", value=0.0, disabled=(dicari == "P"))
            V = st.number_input("Volume (L)", value=0.0, disabled=(dicari == "V"))
        with col2:
            n = st.number_input("Jumlah mol (mol)", value=0.0, disabled=(dicari == "n"))
            T = st.number_input("Suhu (K)", value=0.0, disabled=(dicari == "T"))

        st.info(f"Konstanta gas (R) = {R} L·atm/mol·K")

        if st.button("Hitung"):
            try:
                if dicari == "P":
                    hasil = safe_ratio(n * R * T, V)
                    st.success(f"P = {hasil:.3f} atm")
                    st.markdown("### Cara Kerja")
                    st.latex(r"P=\frac{nRT}{V}")
                    st.latex(fr"P=\frac{{({n})({R})({T})}}{{{V}}}")
                    st.latex(fr"P={hasil:.3f}\,\text{{atm}}")

                elif dicari == "V":
                    hasil = safe_ratio(n * R * T, P)
                    st.success(f"V = {hasil:.3f} L")
                    st.markdown("### Cara Kerja")
                    st.latex(r"V=\frac{nRT}{P}")
                    st.latex(fr"V=\frac{{({n})({R})({T})}}{{{P}}}")
                    st.latex(fr"V={hasil:.3f}\,\text{{L}}")

                elif dicari == "n":
                    hasil = safe_ratio(P * V, (R * T))
                    st.success(f"n = {hasil:.3f} mol")
                    st.markdown("### Cara Kerja")
                    st.latex(r"n=\frac{PV}{RT}")
                    st.latex(fr"n=\frac{{({P})({V})}}{{({R})({T})}}")
                    st.latex(fr"n={hasil:.3f}\,\text{{mol}}")

                elif dicari == "T":
                    hasil = safe_ratio(P * V, n * R)
                    st.success(f"T = {hasil:.3f} K")
                    st.markdown("### Cara Kerja")
                    st.latex(r"T=\frac{PV}{nR}")
                    st.latex(fr"T=\frac{{({P})({V})}}{{({n})({R})}}")
                    st.latex(fr"T={hasil:.3f}\,\text{{K}}")

            except ZeroDivisionError:
                st.error("Tidak boleh ada pembagi bernilai 0.")
        st.markdown("</div>", unsafe_allow_html=True)

    with kanan:
        kalkulator_samping()

# ====================================
# REGRESI LINEAR
# ====================================
elif menu == "📈 Regresi Linear":
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("📈 Regresi Linear (Line Chart)")

    x_input = st.text_input("Data x (pisahkan koma)", "1,2,3,4,5")
    y_input = st.text_input("Data y (pisahkan koma)", "10,8,6,4,2")

    if st.button("Hitung & Grafik"):
        try:
            x = np.array([float(i.strip()) for i in x_input.split(",")])
            y = np.array([float(i.strip()) for i in y_input.split(",")])

            if len(x) != len(y):
                st.error(f"Jumlah data P ({len(x)}) dan V ({len(y)}) tidak sama!")
            elif len(x) < 2:
                st.error("Minimal diperlukan 2 pasang data untuk regresi linear.")
            else:
                m, b = np.polyfit(x, y, 1)
                y_pred = m * x + b

                ss_res = np.sum((y - y_pred) ** 2)
                ss_tot = np.sum((y - np.mean(y)) ** 2)
                r2 = 1 - (ss_res / ss_tot)

                st.success(f"Persamaan: y = {m:.3f}x + {b:.3f}")
                st.info(f"Koefisien Determinasi (R²) = {r2:.4f}")

                df = pd.DataFrame({
                    "P": x,
                    "V (data asli)": y,
                    "V (regresi)": y_pred
                }).sort_values("P")

                st.line_chart(df.set_index("P"))
                st.dataframe(df, use_container_width=True)

        except ValueError:
            st.error("Pastikan semua data berupa angka dan dipisahkan dengan koma.")
    st.markdown("</div>", unsafe_allow_html=True)

# ====================================
# ABOUT
# ====================================
elif menu == "ℹ️ Tentang Aplikasi":
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.title("✨ Tentang Aplikasi ini")
    st.write(
        """
        Kalkulator Gas Ideal merupakan aplikasi berbasis web yang dirancang untuk
        membantu mahasiswa dan pengguna dalam melakukan perhitungan hukum gas ideal
        secara cepat, akurat, dan interaktif.

        Aplikasi ini mempermudah analisis hubungan antara tekanan (P), volume (V),
        suhu (T), dan jumlah mol (n) tanpa perlu melakukan perhitungan manual yang
        kompleks. Dengan antarmuka yang sederhana dan mudah digunakan, aplikasi ini
        mendukung proses pembelajaran serta kegiatan laboratorium.
        """
    )
    st.markdown("</div>", unsafe_allow_html=True)

# ====================================
# FEEDBACK
# ====================================
elif menu == "📬 Kotak Saran":
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.link_button("📬 Isi kotak saran", "https://forms.gle/whtokShqsm9jkQuE6")

    st.write(
        """
        Terima kasih telah berkunjung. Semoga setiap perhitungan yang dilakukan
        dapat membantu anda memahami dunia gas ideal dengan lebih mudah dan menyenangkan.
        Dukungan, kritik, dan saran dari anda menjadi motivasi bagi kami untuk terus
        menghadirkan fitur yang lebih baik.
        """
    )

    st.markdown(
        """
        Tetaplah kuat  
        Walau kadang yang merusak mental justru  
        nilai mata uang rupiah yang semakin lemah
        """
    )

    st.write(
        """
        Dibuat oleh kelompok 3:
        Achmad Rifa`i (2560552), Bianca Titanya Wibowo (2560597),
        Maulida Fathiyyah Khansa (2560666), Naila Safha Azzahra (2560702),
        Sandra Amelia Lian (2560772)
        """
    )
    st.markdown("</div>", unsafe_allow_html=True)

# ====================================
# FOOTER
# ====================================
st.markdown("---")
st.caption("Kelompok 3 kelas 1A")

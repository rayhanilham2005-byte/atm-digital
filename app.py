
import streamlit as st
import pandas as pd
import textwrap

from rekening import (
    buat_daftar_rekening,
    CekSaldo,
    TarikTunai,
    SetorTunai,
    Transfer
)


# ==========================================
# KONFIGURASI APLIKASI
# ==========================================

st.set_page_config(
    page_title="ATM Digital | Smart Banking",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# SESSION STATE
# ==========================================

if "daftar_rekening" not in st.session_state:
    st.session_state.daftar_rekening = buat_daftar_rekening()

if "login" not in st.session_state:
    st.session_state.login = False

if "rekening" not in st.session_state:
    st.session_state.rekening = None

if "menu" not in st.session_state:
    st.session_state.menu = "Menu Transaksi"


# ==========================================
# CSS MODERN DARK FINTECH
# ==========================================

st.markdown("""
<style>

@import url(
'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
);

:root {
    --primary: #6366f1;
    --primary-hover: #4f46e5;
    --background: #0b1120;
    --surface: #151f33;
    --surface-light: #1e293b;
    --border: #29364d;
    --text: #f8fafc;
    --muted: #94a3b8;
}

/* GLOBAL */

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: var(--background);
    color: var(--text);
}

.block-container {
    max-width: 1400px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* HIDE DEFAULT ELEMENTS */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #111a2d;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] > div {
    padding-top: 2rem;
}

[data-testid="stSidebar"] hr {
    border-color: var(--border);
}

/* TEXT */

h1 {
    font-size: 2.2rem !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
    color: white !important;
}

h2, h3 {
    font-weight: 700 !important;
    color: white !important;
}

p, label {
    color: #cbd5e1;
}

/* METRIC */

[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        #1e293b,
        #17243b
    );
    border: 1px solid var(--border);
    padding: 24px;
    border-radius: 18px;
    transition: 0.3s ease;
}

[data-testid="stMetric"]:hover {
    border-color: var(--primary);
    transform: translateY(-3px);
}

[data-testid="stMetricLabel"] {
    color: var(--muted) !important;
}

[data-testid="stMetricValue"] {
    color: white !important;
    font-weight: 800;
}

/* BUTTON */

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(
        135deg,
        #6366f1,
        #4f46e5
    );
    color: white !important;
    border: none;
    border-radius: 11px;
    min-height: 45px;
    font-weight: 700;
    transition: all 0.25s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: linear-gradient(
        135deg,
        #818cf8,
        #6366f1
    );
    border: none;
    box-shadow: 0 5px 20px #6366f144;
    transform: translateY(-2px);
}

/* INPUT */

.stTextInput input,
.stNumberInput input {
    background: #1e293b !important;
    color: white !important;
    border: 1px solid #334155 !important;
    border-radius: 10px !important;
    min-height: 45px;
}

.stTextInput input:focus,
.stNumberInput input:focus {
    border-color: var(--primary) !important;
    box-shadow: 0 0 0 2px #6366f133 !important;
}

/* FORM */

[data-testid="stForm"] {
    background: var(--surface);
    border: 1px solid var(--border);
    padding: 25px;
    border-radius: 18px;
}

/* CONTAINER */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 17px;
}

/* SIDEBAR RADIO */

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 8px;
}

[data-testid="stSidebar"] [role="radio"] {
    padding: 10px 12px;
    border-radius: 9px;
}

/* DATAFRAME */

[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 12px;
    overflow: hidden;
}

/* DIVIDER */

hr {
    border-color: var(--border);
    margin-top: 25px;
    margin-bottom: 25px;
}

/* ALERT */

[data-testid="stAlert"] {
    border-radius: 12px;
}

/* TRANSACTION CARD */

.custom-card {
    background: linear-gradient(
        145deg,
        #1e293b,
        #151f33
    );
    border: 1px solid #334155;
    border-radius: 18px;
    padding: 25px;
    min-height: 150px;
    margin-bottom: 12px;
    transition: 0.3s ease;
}

.custom-card:hover {
    border-color: #6366f1;
    transform: translateY(-3px);
}

.card-icon {
    font-size: 32px;
    margin-bottom: 15px;
}

.card-title {
    color: white;
    font-size: 17px;
    font-weight: 700;
}

.card-description {
    color: #94a3b8;
    font-size: 13px;
    margin-top: 8px;
}

/* LOGIN */

.login-box {
    background: linear-gradient(
        145deg,
        #192640,
        #111a2d
    );
    border: 1px solid #334155;
    padding: 35px;
    border-radius: 22px;
    box-shadow: 0 20px 60px #00000040;
    text-align: center;
}

.login-logo {
    font-size: 55px;
}

.login-title {
    color: white;
    font-size: 30px;
    font-weight: 800;
}

.login-subtitle {
    color: #94a3b8;
    font-size: 12px;
    letter-spacing: 2px;
}

/* MOBILE */

@media(max-width: 768px) {

    .block-container {
        padding: 1rem;
    }

    h1 {
        font-size: 1.7rem !important;
    }

    .custom-card {
        padding: 18px;
    }

}

</style>
""", unsafe_allow_html=True)


# ==========================================
# FUNGSI FORMAT RUPIAH
# ==========================================

def rupiah(angka):
    return f"Rp {angka:,.0f}".replace(",", ".")


# ==========================================
# FUNGSI NAVIGASI
# ==========================================

def pilih_menu(menu):
    st.session_state.menu = menu


# ==========================================
# HALAMAN LOGIN
# ==========================================

if not st.session_state.login:

    st.write("")
    st.write("")

    col1, col2, col3 = st.columns([1, 1.5, 1])

    with col2:

        st.markdown(
            textwrap.dedent("""
            <div class="login-box">
                <div class="login-logo">🏦</div>

                <div class="login-title">
                    ATM DIGITAL
                </div>

                <div class="login-subtitle">
                    SMART BANKING SYSTEM
                </div>
            </div>
            """),
            unsafe_allow_html=True
        )

        st.write("")

        with st.container(border=True):

            st.subheader("Login Nasabah")

            st.caption(
                "Masukkan nomor rekening dan PIN Anda."
            )

            with st.form("form_login"):

                nomor = st.text_input(
                    "Nomor Rekening",
                    placeholder="Contoh: 1234567890"
                )

                pin = st.text_input(
                    "PIN ATM",
                    type="password",
                    max_chars=6,
                    placeholder="Masukkan PIN"
                )

                submit = st.form_submit_button(
                    "MASUK KE ATM →",
                    use_container_width=True
                )

                if submit:

                    rekening = st.session_state.daftar_rekening.get(
                        nomor
                    )

                    if rekening and rekening.verifikasi_pin(pin):

                        st.session_state.login = True
                        st.session_state.rekening = rekening
                        st.session_state.menu = "Menu Transaksi"

                        st.rerun()

                    else:

                        st.error(
                            "Nomor rekening atau PIN salah."
                        )

            st.divider()

            st.caption("AKUN DEMO UNTUK PENGUJIAN")

            st.code(
                "Rekening: 1234567890\nPIN: 123456"
            )


# ==========================================
# HALAMAN ATM SETELAH LOGIN
# ==========================================

else:

    rekening = st.session_state.rekening

    # ======================================
    # SIDEBAR HEADER
    # ======================================

    st.sidebar.markdown(
        textwrap.dedent("""
        <div style="padding:10px 0 20px 0;">

            <div style="font-size:35px;">
                🏦
            </div>

            <div style="
                font-size:22px;
                font-weight:800;
                color:white;
            ">
                ATM DIGITAL
            </div>

            <div style="
                font-size:11px;
                color:#94a3b8;
                letter-spacing:2px;
            ">
                SMART BANKING SYSTEM
            </div>

        </div>
        """),
        unsafe_allow_html=True
    )

    st.sidebar.divider()

    st.sidebar.markdown(
        "##### INFORMASI NASABAH"
    )

    st.sidebar.markdown(
        f"**{rekening.nama}**"
    )

    st.sidebar.caption(
        f"Rekening: {rekening.nomor}"
    )

    st.sidebar.caption(
        f"Saldo: {rupiah(rekening.cek_saldo())}"
    )

    st.sidebar.divider()

    # ======================================
    # MENU NAVIGASI
    # ======================================

    st.sidebar.markdown("##### MENU TRANSAKSI")

    menu = st.sidebar.radio(
        "Pilih menu",
        [
            "Menu Transaksi",
            "Cek Saldo",
            "Tarik Tunai",
            "Setor Tunai",
            "Transfer",
            "Riwayat Transaksi"
        ],
        key="menu",
        label_visibility="collapsed"
    )

    st.sidebar.divider()

    if st.sidebar.button(
        "🚪 LOGOUT",
        use_container_width=True
    ):

        st.session_state.login = False
        st.session_state.rekening = None
        st.session_state.menu = "Menu Transaksi"

        st.rerun()


    # ======================================
    # MENU TRANSAKSI UTAMA
    # ======================================

    if menu == "Menu Transaksi":

        st.title("🏦 ATM DIGITAL")

        st.markdown(
            f"Selamat datang, **{rekening.nama}**!"
        )

        st.caption(
            "Silakan pilih layanan transaksi yang ingin dilakukan."
        )

        st.divider()

        col1, col2 = st.columns(2)

        # KOLOM KIRI

        with col1:

            with st.container(border=True):

                st.markdown(
                    textwrap.dedent("""
                    <div class="card-icon">💰</div>
                    <div class="card-title">Cek Saldo</div>
                    <div class="card-description">
                        Periksa saldo rekening Anda dengan mudah.
                    </div>
                    """),
                    unsafe_allow_html=True
                )

                st.button(
                    "PILIH CEK SALDO →",
                    key="btn_saldo",
                    use_container_width=True,
                    on_click=pilih_menu,
                    args=("Cek Saldo",)
                )

            with st.container(border=True):

                st.markdown(
                    textwrap.dedent("""
                    <div class="card-icon">💵</div>
                    <div class="card-title">Tarik Tunai</div>
                    <div class="card-description">
                        Lakukan penarikan uang dari rekening.
                    </div>
                    """),
                    unsafe_allow_html=True
                )

                st.button(
                    "PILIH TARIK TUNAI →",
                    key="btn_tarik",
                    use_container_width=True,
                    on_click=pilih_menu,
                    args=("Tarik Tunai",)
                )

            with st.container(border=True):

                st.markdown(
                    textwrap.dedent("""
                    <div class="card-icon">💳</div>
                    <div class="card-title">Setor Tunai</div>
                    <div class="card-description">
                        Tambahkan saldo ke rekening Anda.
                    </div>
                    """),
                    unsafe_allow_html=True
                )

                st.button(
                    "PILIH SETOR TUNAI →",
                    key="btn_setor",
                    use_container_width=True,
                    on_click=pilih_menu,
                    args=("Setor Tunai",)
                )

        # KOLOM KANAN

        with col2:

            with st.container(border=True):

                st.markdown(
                    textwrap.dedent("""
                    <div class="card-icon">💸</div>
                    <div class="card-title">Transfer</div>
                    <div class="card-description">
                        Kirim uang ke rekening nasabah lainnya.
                    </div>
                    """),
                    unsafe_allow_html=True
                )

                st.button(
                    "PILIH TRANSFER →",
                    key="btn_transfer",
                    use_container_width=True,
                    on_click=pilih_menu,
                    args=("Transfer",)
                )

            with st.container(border=True):

                st.markdown(
                    textwrap.dedent("""
                    <div class="card-icon">📋</div>
                    <div class="card-title">Riwayat Transaksi</div>
                    <div class="card-description">
                        Lihat seluruh aktivitas transaksi rekening.
                    </div>
                    """),
                    unsafe_allow_html=True
                )

                st.button(
                    "PILIH RIWAYAT →",
                    key="btn_riwayat",
                    use_container_width=True,
                    on_click=pilih_menu,
                    args=("Riwayat Transaksi",)
                )


    # ======================================
    # CEK SALDO
    # ======================================

    elif menu == "Cek Saldo":

        st.title("💰 Cek Saldo")

        st.caption(
            "Informasi saldo rekening nasabah."
        )

        st.divider()

        transaksi = CekSaldo()

        berhasil, saldo = transaksi.proses(rekening)

        if berhasil:

            st.success(
                "Pemeriksaan saldo berhasil."
            )

            st.metric(
                "TOTAL SALDO REKENING",
                rupiah(saldo)
            )

        with st.container(border=True):

            st.subheader("Informasi Rekening")

            st.write("Nama:", rekening.nama)

            st.write("Nomor Rekening:", rekening.nomor)

            st.write("Jenis Rekening: Tabungan")

            st.write("Status Rekening: Aktif")

        st.button(
            "← KEMBALI KE MENU",
            on_click=pilih_menu,
            args=("Menu Transaksi",)
        )


    # ======================================
    # TARIK TUNAI
    # ======================================

    elif menu == "Tarik Tunai":

        st.title("💵 Tarik Tunai")

        st.caption(
            "Lakukan penarikan uang dari rekening Anda."
        )

        st.divider()

        st.metric(
            "SALDO TERSEDIA",
            rupiah(rekening.cek_saldo())
        )

        with st.container(border=True):

            st.subheader("Form Penarikan")

            with st.form("form_tarik"):

                jumlah = st.number_input(
                    "Jumlah Penarikan",
                    min_value=0,
                    step=50000,
                    format="%d"
                )

                submit = st.form_submit_button(
                    "PROSES PENARIKAN",
                    use_container_width=True
                )

                if submit:

                    transaksi = TarikTunai(jumlah)

                    berhasil, pesan = transaksi.proses(
                        rekening
                    )

                    if berhasil:

                        st.success(pesan)

                        st.metric(
                            "SISA SALDO",
                            rupiah(rekening.cek_saldo())
                        )

                    else:

                        st.error(pesan)

        st.button(
            "← KEMBALI KE MENU",
            on_click=pilih_menu,
            args=("Menu Transaksi",)
        )


    # ======================================
    # SETOR TUNAI
    # ======================================

    elif menu == "Setor Tunai":

        st.title("💳 Setor Tunai")

        st.caption(
            "Tambahkan uang ke rekening Anda."
        )

        st.divider()

        with st.container(border=True):

            st.subheader("Form Setoran")

            with st.form("form_setor"):

                jumlah = st.number_input(
                    "Jumlah Setoran",
                    min_value=0,
                    step=50000,
                    format="%d"
                )

                submit = st.form_submit_button(
                    "PROSES SETORAN",
                    use_container_width=True
                )

                if submit:

                    transaksi = SetorTunai(jumlah)

                    berhasil, pesan = transaksi.proses(
                        rekening
                    )

                    if berhasil:

                        st.success(pesan)

                        st.metric(
                            "SALDO TERBARU",
                            rupiah(rekening.cek_saldo())
                        )

                    else:

                        st.error(pesan)

        st.button(
            "← KEMBALI KE MENU",
            on_click=pilih_menu,
            args=("Menu Transaksi",)
        )


    # ======================================
    # TRANSFER
    # ======================================

    elif menu == "Transfer":

        st.title("💸 Transfer Uang")

        st.caption(
            "Kirim uang ke rekening nasabah lainnya."
        )

        st.divider()

        st.metric(
            "SALDO TERSEDIA",
            rupiah(rekening.cek_saldo())
        )

        with st.container(border=True):

            st.subheader("Form Transfer")

            with st.form("form_transfer"):

                nomor_tujuan = st.text_input(
                    "Nomor Rekening Tujuan",
                    placeholder="Masukkan nomor rekening"
                )

                jumlah = st.number_input(
                    "Nominal Transfer",
                    min_value=0,
                    step=50000,
                    format="%d"
                )

                submit = st.form_submit_button(
                    "KIRIM TRANSFER",
                    use_container_width=True
                )

                if submit:

                    tujuan = (
                        st.session_state.daftar_rekening.get(
                            nomor_tujuan
                        )
                    )

                    if tujuan is None:

                        st.error(
                            "Rekening tujuan tidak ditemukan."
                        )

                    else:

                        transaksi = Transfer(
                            tujuan,
                            jumlah
                        )

                        berhasil, pesan = transaksi.proses(
                            rekening
                        )

                        if berhasil:

                            st.success(pesan)

                            st.metric(
                                "SISA SALDO",
                                rupiah(rekening.cek_saldo())
                            )

                        else:

                            st.error(pesan)

        st.button(
            "← KEMBALI KE MENU",
            on_click=pilih_menu,
            args=("Menu Transaksi",)
        )


    # ======================================
    # RIWAYAT TRANSAKSI
    # ======================================

    elif menu == "Riwayat Transaksi":

        st.title("📋 Riwayat Transaksi")

        st.caption(
            "Daftar aktivitas transaksi rekening Anda."
        )

        st.divider()

        if rekening.riwayat:

            data = pd.DataFrame(
                rekening.riwayat[::-1]
            )

            data["Jumlah"] = data["Jumlah"].apply(
                rupiah
            )

            st.dataframe(
                data,
                use_container_width=True,
                hide_index=True
            )

            st.success(
                f"Total {len(rekening.riwayat)} transaksi tercatat."
            )

        else:

            st.info(
                "Belum ada riwayat transaksi."
            )

        st.button(
            "← KEMBALI KE MENU",
            on_click=pilih_menu,
            args=("Menu Transaksi",)
        )


# ==========================================
# FOOTER
# ==========================================

st.markdown(
    textwrap.dedent("""
    <div style="
        margin-top:50px;
        padding:20px 0;
        border-top:1px solid #29364d;
        text-align:center;
        color:#64748b;
        font-size:12px;
    ">
        ATM DIGITAL · SMART BANKING SYSTEM
        <br>
        Python · Streamlit · Object Oriented Programming
    </div>
    """),
    unsafe_allow_html=True
)

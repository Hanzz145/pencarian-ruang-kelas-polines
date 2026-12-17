import streamlit as st
from datetime import date, time

# =====================================
# KONFIGURASI HALAMAN
# =====================================
st.set_page_config(
    page_title="Pencarian Ruang Kelas UNITY",
    page_icon="🏫",
    layout="wide"
)

st.markdown(
    """
    <style>
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(180deg, #f4f7fb 0%, #ffffff 280px);
    }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stMainBlockContainer"] {
        max-width: 1280px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }
    [data-testid="stSidebar"] {
        background: #101828;
    }
    [data-testid="stSidebar"] * { color: #f2f4f7; }
    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        border-radius: 8px;
        padding: 0.25rem 0.4rem;
    }
    [data-testid="stMetric"] {
        background: #ffffff;
        border: 1px solid #e4e7ec;
        border-radius: 14px;
        padding: 1rem 1.15rem;
        box-shadow: 0 2px 8px rgba(16, 24, 40, 0.04);
    }
    .stButton > button[kind="primary"] {
        border-radius: 10px;
        font-weight: 600;
    }
    [data-testid="stDataFrame"] {
        border: 1px solid #e4e7ec;
        border-radius: 12px;
        overflow: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# =====================================
# LOGIN
# Username bebas; password tetap untuk demonstrasi.
# =====================================
peran_sistem = ["Mahasiswa", "Admin PBM"]

if "sudah_login" not in st.session_state:
    st.session_state.sudah_login = False

if st.session_state.sudah_login and "peran_pengguna" not in st.session_state:
    st.session_state.sudah_login = False

if st.session_state.sudah_login and st.session_state.get("peran_pengguna") not in peran_sistem:
    st.session_state.sudah_login = False
    st.session_state.pop("nama_pengguna", None)
    st.session_state.pop("peran_pengguna", None)

if not st.session_state.sudah_login:
    st.title("🏫 UNITY Room Finder")
    st.write("Temukan ruang kelas yang tepat, sesuai lokasi dan jadwal Anda.")
    st.caption(
        "Akun demonstrasi: username bebas · pilih peran · password **1234**"
    )

    tab_login, tab_pemulihan = st.tabs(["Login", "Lupa Password?"])

    with tab_login:
        with st.form("form_login"):
            nama_pengguna = st.text_input("Username", key="login_username")
            peran_pengguna = st.selectbox("Peran", peran_sistem)
            kata_sandi = st.text_input(
                "Password",
                type="password",
                key="login_password"
            )
            masuk = st.form_submit_button("Login")

        if masuk:
            if nama_pengguna.strip() and kata_sandi == "1234":
                st.session_state.sudah_login = True
                st.session_state.nama_pengguna = nama_pengguna.strip()
                st.session_state.peran_pengguna = peran_pengguna
                st.rerun()
            else:
                st.error("Username wajib diisi dan password harus benar.")

    with tab_pemulihan:
        st.subheader("Pemulihan Akses")
        st.write(
            "Masukkan username untuk melihat petunjuk akses. "
            "Username boleh berupa nama pilihan Anda."
        )
        with st.form("form_pemulihan"):
            username_pemulihan = st.text_input(
                "Username",
                key="recovery_username"
            )
            pulihkan = st.form_submit_button("Pulihkan Akses")

        if pulihkan:
            if username_pemulihan.strip():
                st.info(
                    "Aplikasi ini menggunakan satu password bersama untuk "
                    "semua pengguna dan belum menyimpan akun atau menyediakan "
                    "verifikasi identitas. Untuk versi demonstrasi ini, "
                    "gunakan password **1234** pada tab Login."
                )
            else:
                st.error("Masukkan username terlebih dahulu.")

    st.stop()

# =====================================
# DATA GEDUNG
# Jumlah ruang per lantai merupakan data simulasi.
# =====================================
gedung = [
    {
        "id_gedung": 1, "nama_gedung": "Gedung AB Lama",
        "kode_ruang": "ABL", "jumlah_lantai": 3,
        "ruang_per_lantai": 5
    },
    {
        "id_gedung": 2, "nama_gedung": "Gedung AB Baru",
        "kode_ruang": "ABN", "jumlah_lantai": 3,
        "ruang_per_lantai": 3
    },
    {
        "id_gedung": 3, "nama_gedung": "Gedung GKT",
        "kode_ruang": "GKT", "jumlah_lantai": 8,
        "ruang_per_lantai": 5
    },
]

# =====================================
# DATA RUANG KELAS
# =====================================
ruang_kelas = []
kapasitas_contoh = [30, 35, 40, 45, 50]
fasilitas_contoh = [
    "Proyektor",
    "Proyektor, AC",
    "Papan tulis",
    "Papan tulis, AC",
    "Proyektor, AC"
]

for data_gedung in gedung:
    for lantai in range(1, data_gedung["jumlah_lantai"] + 1):
        for nomor_ruang in range(1, data_gedung["ruang_per_lantai"] + 1):
            nomor_data = len(ruang_kelas)
            ruang_kelas.append({
                "id_ruang": nomor_data + 1,
                "nama_ruang": (
                    f"{data_gedung['kode_ruang']}-{lantai}{nomor_ruang:02d}"
                ),
                "id_gedung": data_gedung["id_gedung"],
                "lantai": lantai,
                "kapasitas": kapasitas_contoh[
                    nomor_data % len(kapasitas_contoh)
                ],
                "fasilitas": fasilitas_contoh[
                    nomor_data % len(fasilitas_contoh)
                ]
            })

# =====================================
# DATA DOSEN
# =====================================
dosen = [
    {"id_dosen": 1, "nama_dosen": "Dosen A"},
    {"id_dosen": 2, "nama_dosen": "Dosen B"},
    {"id_dosen": 3, "nama_dosen": "Dosen C"},
    {"id_dosen": 4, "nama_dosen": "Dosen D"},
    {"id_dosen": 5, "nama_dosen": "Dosen E"},
    {"id_dosen": 6, "nama_dosen": "Dosen F"},
    {"id_dosen": 7, "nama_dosen": "Dosen G"},
    {"id_dosen": 8, "nama_dosen": "Dosen H"},
    {"id_dosen": 9, "nama_dosen": "Dosen I"},
    {"id_dosen": 10, "nama_dosen": "Dosen J"},
]

# =====================================
# DATA JADWAL KULIAH
# Hari menggunakan nama hari Indonesia
# =====================================
jadwal_kuliah = [
    {
        "id_jadwal": 1, "id_ruang": 1,
        "hari": "Senin", "mulai": time(8, 0),
        "selesai": time(10, 0),
        "mata_kuliah": "Pengantar Bisnis",
        "id_dosen": 1
    },
    {
        "id_jadwal": 2, "id_ruang": 2,
        "hari": "Senin", "mulai": time(10, 0),
        "selesai": time(12, 0),
        "mata_kuliah": "Manajemen",
        "id_dosen": 2
    },
    {
        "id_jadwal": 3, "id_ruang": 4,
        "hari": "Selasa", "mulai": time(8, 0),
        "selesai": time(12, 0),
        "mata_kuliah": "Administrasi Bisnis",
        "id_dosen": 3
    },
    {
        "id_jadwal": 4, "id_ruang": 3,
        "hari": "Rabu", "mulai": time(13, 0),
        "selesai": time(15, 0),
        "mata_kuliah": "Komunikasi Bisnis",
        "id_dosen": 1
    },
    {
        "id_jadwal": 5, "id_ruang": 6,
        "hari": "Kamis", "mulai": time(9, 0),
        "selesai": time(11, 0),
        "mata_kuliah": "Kewirausahaan",
        "id_dosen": 2
    },
]

# =====================================
# MATRIKS IZIN TINDAKAN
# =====================================
matriks_izin = [
    {
        "Tindakan": "Login ke sistem",
        "Mahasiswa": "Boleh",
        "Admin PBM": "Boleh",
    },
    {
        "Tindakan": "Melihat dashboard utama",
        "Mahasiswa": "Boleh",
        "Admin PBM": "Boleh",
    },
    {
        "Tindakan": "Mencari ruang kelas kosong",
        "Mahasiswa": "Boleh",
        "Admin PBM": "Boleh",
    },
    {
        "Tindakan": "Melihat detail dan kapasitas ruang",
        "Mahasiswa": "Boleh",
        "Admin PBM": "Boleh",
    },
    {
        "Tindakan": "Melihat jadwal penggunaan ruang",
        "Mahasiswa": "Boleh",
        "Admin PBM": "Boleh",
    },
    {
        "Tindakan": "Mengajukan peminjaman ruang kelas",
        "Mahasiswa": "Boleh",
        "Admin PBM": "Tidak",
    },
    {
        "Tindakan": "Melihat status pengajuan ruang kelas",
        "Mahasiswa": "Boleh",
        "Admin PBM": "Boleh",
    },
    {
        "Tindakan": "Membatalkan pengajuan / peminjaman ruang",
        "Mahasiswa": "Boleh",
        "Admin PBM": "Boleh",
    },
    {
        "Tindakan": "Memverifikasi dan menyetujui / menolak pengajuan",
        "Mahasiswa": "Tidak",
        "Admin PBM": "Boleh",
    },
    {
        "Tindakan": "Mengelola data ruang kelas (tambah, ubah, hapus ruang)",
        "Mahasiswa": "Tidak",
        "Admin PBM": "Boleh",
    },
    {
        "Tindakan": "Mengelola jadwal kuliah rutin & pemblokiran ruang",
        "Mahasiswa": "Tidak",
        "Admin PBM": "Boleh",
    },
    {
        "Tindakan": "Melihat dan mengunduh laporan rekapitulasi peminjaman",
        "Mahasiswa": "Tidak",
        "Admin PBM": "Boleh",
    },
]

nama_hari = [
    "Senin", "Selasa", "Rabu", "Kamis",
    "Jumat", "Sabtu", "Minggu"
]

# =====================================
# NAVIGASI DAN TAMPILAN
# =====================================
def status_ruang_pada_waktu(hari, jam_mulai, jam_selesai):
    status = []
    for ruang in ruang_kelas:
        data_gedung = next(
            item for item in gedung
            if item["id_gedung"] == ruang["id_gedung"]
        )
        terpakai = any(
            jadwal["id_ruang"] == ruang["id_ruang"]
            and jadwal["hari"] == hari
            and jam_mulai < jadwal["selesai"]
            and jam_selesai > jadwal["mulai"]
            for jadwal in jadwal_kuliah
        )
        status.append({
            "Nama Ruang": ruang["nama_ruang"],
            "Gedung": data_gedung["nama_gedung"],
            "Status": "Sedang digunakan" if terpakai else "Tersedia"
        })
    return status


with st.sidebar:
    st.title("🏫 UNITY")
    st.caption(f"Masuk sebagai **{st.session_state.nama_pengguna}**")

    if st.session_state.peran_pengguna == "Admin PBM":
        st.success("🔧 Peran: Admin PBM")
        menu_sistem = [
            "Dashboard",
            "Cari Ruang",
            "Data Ruang",
            "Jadwal Kuliah",
            "Data Dosen",
            "Tentang Sistem"
        ]
    else:
        st.info("🎓 Peran: Mahasiswa")
        menu_sistem = [
            "Dashboard",
            "Cari Ruang",
            "Data Ruang",
            "Jadwal Kuliah",
            "Tentang Sistem"
        ]

    halaman = st.radio(
        "Navigasi",
        menu_sistem,
        label_visibility="collapsed"
    )
    st.divider()
    if st.button("Logout", use_container_width=True):
        st.session_state.sudah_login = False
        st.session_state.pop("nama_pengguna", None)
        st.session_state.pop("peran_pengguna", None)
        st.rerun()

if halaman == "Dashboard":
    if st.session_state.peran_pengguna == "Admin PBM":
        st.title("🔧 Dashboard Admin PBM")
        st.write("Panel pengelola ruang untuk memantau ketersediaan, ruang, jadwal, dan data dosen.")
        st.success("Akses Admin PBM: dapat meninjau seluruh data operasional sistem.")
    else:
        st.title("🎓 Dashboard Mahasiswa")
        st.write("Panel pencarian ruang untuk menemukan ruang yang tersedia pada jadwal Anda.")
        st.info("Akses Mahasiswa: gunakan pencarian ruang untuk melihat ketersediaan dan jadwal.")

    kolom_tanggal, kolom_mulai, kolom_selesai = st.columns(3)
    with kolom_tanggal:
        tanggal_dashboard = st.date_input(
            "Tanggal",
            value=date.today(),
            key="dashboard_tanggal"
        )
    with kolom_mulai:
        mulai_dashboard = st.time_input(
            "Jam mulai",
            value=time(10, 0),
            key="dashboard_mulai"
        )
    with kolom_selesai:
        selesai_dashboard = st.time_input(
            "Jam selesai",
            value=time(12, 0),
            key="dashboard_selesai"
        )

    if mulai_dashboard >= selesai_dashboard:
        st.warning("Jam selesai harus lebih akhir daripada jam mulai.")
    else:
        hari_dashboard = nama_hari[tanggal_dashboard.weekday()]
        status_dashboard = status_ruang_pada_waktu(
            hari_dashboard, mulai_dashboard, selesai_dashboard
        )
        jumlah_tersedia = sum(
            item["Status"] == "Tersedia" for item in status_dashboard
        )
        jumlah_terpakai = len(status_dashboard) - jumlah_tersedia

        st.caption(
            f"Status untuk {hari_dashboard}, "
            f"{tanggal_dashboard.strftime('%d-%m-%Y')} · "
            f"{mulai_dashboard.strftime('%H:%M')}–"
            f"{selesai_dashboard.strftime('%H:%M')}"
        )
        metrik = st.columns(3)
        with metrik[0]:
            with st.container(border=True):
                st.metric("Total Ruang", len(ruang_kelas))
        with metrik[1]:
            with st.container(border=True):
                st.metric("Tersedia", jumlah_tersedia)
        with metrik[2]:
            with st.container(border=True):
                st.metric("Terpakai", jumlah_terpakai)

        ringkasan_gedung = []
        for data_gedung in gedung:
            ruang_gedung = [
                item for item in status_dashboard
                if item["Gedung"] == data_gedung["nama_gedung"]
            ]
            tersedia_gedung = sum(
                item["Status"] == "Tersedia" for item in ruang_gedung
            )
            ringkasan_gedung.append({
                "Gedung": data_gedung["nama_gedung"],
                "Tersedia": tersedia_gedung,
                "Terpakai": len(ruang_gedung) - tersedia_gedung
            })

        st.subheader("Ketersediaan per Gedung")
        st.bar_chart(
            ringkasan_gedung,
            x="Gedung",
            y=["Tersedia", "Terpakai"],
            use_container_width=True
        )

elif halaman == "Cari Ruang":
    st.title("🔎 Pencarian Ruang Kelas")
    st.write(
        "Cari berdasarkan gedung atau nomor ruang, lalu periksa kapasitas, "
        "jadwal, dan status penggunaan."
    )

    with st.container(border=True):
        kolom_gedung, kolom_nomor, kolom_lantai = st.columns([1.2, 1, 0.8])
        with kolom_gedung:
            pilihan_gedung = st.selectbox(
                "Nama gedung",
                ["Semua Gedung"] + [item["nama_gedung"] for item in gedung],
                key="cari_gedung"
            )
        with kolom_nomor:
            pencarian_ruang = st.text_input(
                "Nomor / nama ruang",
                placeholder="Contoh: GKT-203",
                key="cari_nomor_ruang"
            ).strip().casefold()
        if pilihan_gedung == "Semua Gedung":
            jumlah_lantai_pilihan = max(
                item["jumlah_lantai"] for item in gedung
            )
        else:
            jumlah_lantai_pilihan = next(
                item["jumlah_lantai"] for item in gedung
                if item["nama_gedung"] == pilihan_gedung
            )
        with kolom_lantai:
            pilihan_lantai = st.selectbox(
                "Lantai",
                ["Semua Lantai", *range(1, jumlah_lantai_pilihan + 1)],
                key="cari_lantai"
            )

        kolom_tanggal, kolom_mulai, kolom_selesai, kolom_kapasitas = st.columns(4)
        with kolom_tanggal:
            tanggal = st.date_input(
                "Tanggal penggunaan",
                value=date.today(),
                key="cari_tanggal"
            )
        with kolom_mulai:
            jam_mulai = st.time_input(
                "Jam mulai",
                value=time(10, 0),
                key="cari_mulai"
            )
        with kolom_selesai:
            jam_selesai = st.time_input(
                "Jam selesai",
                value=time(12, 0),
                key="cari_selesai"
            )
        with kolom_kapasitas:
            kapasitas_min = st.number_input(
                "Kapasitas minimal",
                min_value=1,
                max_value=200,
                value=20,
                key="cari_kapasitas"
            )

        kriteria_saat_ini = (
            pilihan_gedung, pencarian_ruang, pilihan_lantai, tanggal,
            jam_mulai, jam_selesai, kapasitas_min
        )
        cari_ditekan = st.button(
            "🔍 Cari Ruang Kelas",
            type="primary",
            use_container_width=True
        )

    if cari_ditekan:
        if jam_mulai >= jam_selesai:
            st.session_state.pop("hasil_pencarian", None)
            st.session_state.pop("kriteria_pencarian", None)
            st.error("Jam selesai harus lebih akhir daripada jam mulai.")
        else:
            hari_dicari = nama_hari[tanggal.weekday()]
            hasil = []
            for ruang in ruang_kelas:
                data_gedung = next(
                    item for item in gedung
                    if item["id_gedung"] == ruang["id_gedung"]
                )
                if (
                    pilihan_gedung != "Semua Gedung"
                    and data_gedung["nama_gedung"] != pilihan_gedung
                ):
                    continue
                if pencarian_ruang and pencarian_ruang not in ruang["nama_ruang"].casefold():
                    continue
                if (
                    pilihan_lantai != "Semua Lantai"
                    and ruang["lantai"] != pilihan_lantai
                ):
                    continue
                if ruang["kapasitas"] < kapasitas_min:
                    continue
                sedang_digunakan = any(
                    jadwal["id_ruang"] == ruang["id_ruang"]
                    and jadwal["hari"] == hari_dicari
                    and jam_mulai < jadwal["selesai"]
                    and jam_selesai > jadwal["mulai"]
                    for jadwal in jadwal_kuliah
                )
                jadwal_hari_ini = [
                    (
                        f"{jadwal['mulai'].strftime('%H:%M')}–"
                        f"{jadwal['selesai'].strftime('%H:%M')} "
                        f"{jadwal['mata_kuliah']}"
                    )
                    for jadwal in jadwal_kuliah
                    if (
                        jadwal["id_ruang"] == ruang["id_ruang"]
                        and jadwal["hari"] == hari_dicari
                    )
                ]
                hasil.append({
                    "Nama Ruang": ruang["nama_ruang"],
                    "Gedung": data_gedung["nama_gedung"],
                    "Lantai": ruang["lantai"],
                    "Kapasitas": ruang["kapasitas"],
                    "Fasilitas": ruang["fasilitas"],
                    "Jadwal hari ini": (
                        "; ".join(jadwal_hari_ini) if jadwal_hari_ini
                        else "Tidak ada jadwal"
                    ),
                    "Status": (
                        "Sedang digunakan" if sedang_digunakan else "Tersedia"
                    )
                })
            st.session_state.hasil_pencarian = hasil
            st.session_state.kriteria_pencarian = kriteria_saat_ini

    if (
        st.session_state.get("kriteria_pencarian") == kriteria_saat_ini
        and "hasil_pencarian" in st.session_state
    ):
        hasil = st.session_state.hasil_pencarian
        st.divider()
        st.subheader("Hasil Pencarian")
        st.caption(
            f"{tanggal.strftime('%d-%m-%Y')} · "
            f"{nama_hari[tanggal.weekday()]} · "
            f"{jam_mulai.strftime('%H:%M')}–"
            f"{jam_selesai.strftime('%H:%M')}"
        )
        if hasil:
            tersedia = sum(item["Status"] == "Tersedia" for item in hasil)
            digunakan = len(hasil) - tersedia
            st.info(
                f"{len(hasil)} ruang ditemukan · {tersedia} tersedia · "
                f"{digunakan} sedang digunakan."
            )
            st.dataframe(hasil, use_container_width=True, hide_index=True)
        else:
            st.warning("Tidak ditemukan ruang yang sesuai kriteria.")

elif halaman == "Data Ruang":
    st.title("🏢 Data Ruang Kelas")
    st.write("Daftar ruang, gedung, lantai, kapasitas, dan fasilitas.")
    data_ruang = []
    for ruang in ruang_kelas:
        data_gedung = next(
            item for item in gedung
            if item["id_gedung"] == ruang["id_gedung"]
        )
        data_ruang.append({
            "Nama Ruang": ruang["nama_ruang"],
            "Gedung": data_gedung["nama_gedung"],
            "Lantai": ruang["lantai"],
            "Kapasitas": ruang["kapasitas"],
            "Fasilitas": ruang["fasilitas"]
        })
    st.dataframe(data_ruang, use_container_width=True, hide_index=True)

elif halaman == "Jadwal Kuliah":
    st.title("🗓️ Jadwal Kuliah")
    st.write("Jadwal mata kuliah beserta pengajar dan lokasi ruang.")
    data_jadwal = []
    for jadwal in jadwal_kuliah:
        ruang = next(
            item for item in ruang_kelas
            if item["id_ruang"] == jadwal["id_ruang"]
        )
        data_gedung = next(
            item for item in gedung
            if item["id_gedung"] == ruang["id_gedung"]
        )
        pengajar = next(
            item for item in dosen
            if item["id_dosen"] == jadwal["id_dosen"]
        )
        data_jadwal.append({
            "Hari": jadwal["hari"],
            "Jam": (
                f"{jadwal['mulai'].strftime('%H:%M')}–"
                f"{jadwal['selesai'].strftime('%H:%M')}"
            ),
            "Mata Kuliah": jadwal["mata_kuliah"],
            "Dosen": pengajar["nama_dosen"],
            "Ruang": ruang["nama_ruang"],
            "Gedung": data_gedung["nama_gedung"],
            "Lantai": ruang["lantai"]
        })
    st.dataframe(data_jadwal, use_container_width=True, hide_index=True)

elif halaman == "Data Dosen":
    if st.session_state.peran_pengguna != "Admin PBM":
        st.error("Halaman ini hanya tersedia untuk Admin PBM.")
        st.stop()

    st.title("👩‍🏫 Data Dosen")
    st.write("Daftar dosen yang tercatat pada data aplikasi.")
    st.dataframe(
        [
            {"ID Dosen": item["id_dosen"], "Nama Dosen": item["nama_dosen"]}
            for item in dosen
        ],
        use_container_width=True,
        hide_index=True
    )

else:
    st.title("ℹ️ Tentang Sistem")
    st.write(
        "UNITY Room Finder membantu mencari ruang kelas yang tidak "
        "memiliki jadwal kuliah pada waktu yang dipilih."
    )
    st.subheader("Matriks Izin Tindakan")
    st.dataframe(matriks_izin, use_container_width=True, hide_index=True)
    st.subheader("Cara kerja pencarian")
    st.markdown(
        """
        1. Pilih gedung, lantai, tanggal, jam penggunaan, dan kapasitas minimum.
        2. Tekan **Cari Ruang Kelas**.
        3. Sistem menyaring ruang berdasarkan lokasi dan kapasitas.
        4. Ruang yang memiliki jadwal bertabrakan pada hari dan waktu tersebut
           tidak ditampilkan sebagai ruang tersedia.
        """
    )
    st.subheader("Aturan bentrokan")
    st.write(
        "Jadwal bentrok jika waktu pencarian dimulai sebelum jadwal kuliah "
        "selesai dan berakhir setelah jadwal kuliah dimulai. Jadwal yang "
        "bersebelahan tanpa tumpang tindih tidak dianggap bentrok."
    )
    st.subheader("Sumber dan batasan data")
    st.warning(
        "Data gedung, ruang, dosen, dan jadwal merupakan data simulasi, "
        "bukan data resmi UNITY. Jadwal berulang berdasarkan hari dalam "
        "minggu dan belum memperhitungkan kalender akademik atau hari libur."
    )
    st.caption(
        f"{len(gedung)} gedung · {len(ruang_kelas)} ruang · "
        f"{len(dosen)} dosen · {len(jadwal_kuliah)} jadwal contoh"
    )
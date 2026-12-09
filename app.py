

import streamlit as st
import os

st.set_page_config(
    page_title="Untuk Kamu ❤️",
    page_icon="❤️",
    layout="centered"
)

# =========================
# DESAIN WEBSITE
# =========================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #ff9a9e, #fecfef, #ffe4e1);
}
h1, h2, h3 {
    color: #b22255;
    text-align: center;
}
.surat {
    background: white;
    padding: 25px;
    border-radius: 20px;
    line-height: 2;
    color: #5a2a3a;
    font-size: 16px;
}
.kotak {
    background: #fff0f5;
    padding: 18px;
    border-radius: 15px;
    text-align: center;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)


# =========================
# HALAMAN UTAMA
# =========================

st.title("❤️ Allow Sayangg Cuu ❤️")
st.subheader("Abangg buat ini khusus buat Dedee")
st.write("---")


# =========================
# FOTO KENANGAN
# =========================

st.header("📸 Foto Kenangan Kita")

col1, col2 = st.columns(2)

with col1:
    if os.path.exists("foto1.jpeg"):
        st.image("foto1.jpeg", caption="Foto kita di Tor Sibohi ❤️")
    else:
        st.warning("Masukkan foto1.jpeg")

with col2:
    if os.path.exists("foto2.jpeg"):
        st.image("foto2.jpeg", caption="Photobooth pertama kita 💕")
    else:
        st.warning("Masukkan foto2.jpeg")

col3, col4 = st.columns(2)

with col3:
    if os.path.exists("foto3.jpeg"):
        st.image("foto3.jpeg", caption="Fotbar pertama kita 🥰")
    else:
        st.warning("Masukkan foto3.jpeg")

with col4:
    if os.path.exists("foto4.jpeg"):
        st.image("foto4.jpeg", caption="Kenangan indah kita 🌹")
    else:
        st.warning("Masukkan foto4.jpeg")


st.write("---")


# =========================
# SURAT CINTA
# =========================

st.header("💌 Surat Panjang Untukmu")

st.markdown("""
<div class="surat">

Allow Sayangg Cuu ❤️

Kalau dedee lagi baca ini, berarti abangg berhasil
bikin dedee senyum sebelum membaca suratnya. Hehe.

Sejak dedee hadir, hari-hari abangg berubah.
Yang tadinya biasa saja, sekarang jadi lebih berwarna.

Chat dari dedee selalu berhasil bikin abangg senyum sendiri.

Abangg tahu abangg nggak sempurna.
Kadang kita berbeda pendapat, kadang ngambek,
dan kadang ada hal kecil yang membuat kita bertengkar.

Tapi abangg ingin kita selalu belajar memahami satu sama lain.

Abangg nggak janji semuanya akan selalu mudah,
tetapi abangg akan berusaha menjaga hubungan ini
dengan penuh perhatian dan rasa sayang.

Terima kasih sudah hadir dalam kehidupan abangg.
Terima kasih sudah menjadi bagian dari banyak kenangan indah.

Abangg ingin kita terus membuat cerita baru,
mengunjungi banyak tempat, mengambil banyak foto,
dan menikmati banyak momen bersama.

Semoga kita selalu bisa saling menghargai,
saling mendukung, dan saling membahagiakan.

Abangg sayang banget sama dedee.

Hari ini, besok, dan semoga banyak hari indah berikutnya.

Wopyuu sayangg ❤️

<b>- Dari seseorang yang bersyukur bisa mengenal kamu ❤️</b>

</div>
""", unsafe_allow_html=True)


st.write("---")


# =========================
# 10 ALASAN SAYANG
# =========================

st.header("🥰 10 Alasan Kenapa Abangg Sayang Dedee")

alasan = [
    "Senyum dedee bikin hari abangg lebih berwarna ❤️",
    "Cara dedee tertawa selalu bikin abangg ikut bahagia 💕",
    "Dedee punya cara sendiri untuk membuat abangg nyaman 🥰",
    "Dedee selalu punya tempat spesial di hati abangg 💗",
    "Abangg suka menghabiskan waktu bersama dedee 🌹",
    "Dedee membuat banyak kenangan indah bersama abangg 📸",
    "Abangg suka perhatian kecil dari dedee ❤️",
    "Dedee selalu punya cerita menarik untuk dibagikan 💌",
    "Abangg ingin terus belajar memahami dedee 💞",
    "Karena dedee adalah dedee, dan itu sudah istimewa ❤️"
]

for i, a in enumerate(alasan, 1):
    st.markdown(
        f'<div class="kotak">{i}. {a}</div>',
        unsafe_allow_html=True
    )


st.write("---")


# =========================
# 25 PERTANYAAN
# =========================

st.header("💘 25 Pertanyaan Untuk Dedee")
st.write("Jawab semuanya dengan jujur yaa sayangg ❤️")

pertanyaan = [
    ("1. Seberapa sayang dedee sama abangg?",
     ["Sayang banget ❤️", "Sayang polll 💗", "Nggak bisa diukur 🥰"]),

    ("2. Apa kesan pertama dedee saat ketemu abangg?",
     ["Biasa aja 😆", "Mulai tertarik ❤️", "Langsung suka 💕"]),

    ("3. Apakah dedee bahagia sama abangg?",
     ["Bahagia banget ❤️", "Bahagia selalu 🥰", "Paling bahagia 💗"]),

    ("4. Siapa yang paling sering ngambek?",
     ["Abangg 😝", "Dedee 🤭", "Dua-duanya 😂"]),

    ("5. Kalau abangg kangen, dedee mau?",
     ["Video call 📱", "Ketemu langsung ❤️", "Telepon lama-lama 💗"]),

    ("6. Apa yang paling disukai dari abangg?",
     ["Senyumnya 😍", "Perhatiannya 💕", "Semuanya ❤️"]),

    ("7. Mau nggak jalan-jalan bareng abangg?",
     ["Mau banget 🥰", "Kapan kita pergi? ❤️", "Ayo sekarang 😆"]),

    ("8. Kalau kita berbeda pendapat, bagaimana?",
     ["Bicarakan baik-baik ❤️", "Saling memahami 💗", "Cari jalan tengah 🥰"]),

    ("9. Suka nggak kalau abangg kasih kejutan?",
     ["Suka banget 🎁", "Suka sekali 💕", "Suka kalau sederhana ❤️"]),

    ("10. Mau nggak membuat kenangan baru?",
     ["Mau banget 📸", "Harus dong ❤️", "Sebanyak-banyaknya 🥰"]),

    ("11. Kalau abangg lagi sedih, dedee akan?",
     ["Menghibur abangg ❤️", "Menemani abangg 🥺", "Mendengarkan cerita 💗"]),

    ("12. Tempat impian untuk dikunjungi bersama?",
     ["Pantai 🌊", "Pegunungan 🏔️", "Tempat romantis 🌹"]),

    ("13. Mau foto bareng lebih banyak lagi?",
     ["Mauuu 📸", "Sampai galeri penuh ❤️", "Wajib banget 🥰"]),

    ("14. Apa harapan dedee untuk hubungan kita?",
     ["Selalu bahagia ❤️", "Saling memahami 💗", "Semakin baik bersama 🥰"]),

    ("15. Masih mau sama abangg?",
     ["Mauuu ❤️", "Mau banget 💕", "Tentu saja 🥰"]),

    ("16. Siapa yang paling lucu?",
     ["Abangg 😂", "Dedee 🤭", "Sama-sama lucu ❤️"]),

    ("17. Kalau abangg ngajak makan, dedee pilih?",
     ["Bakso 🍜", "Mie ayam 🍲", "Apa saja asal bersama ❤️"]),

    ("18. Lebih suka hadiah apa dari abangg?",
     ["Bunga 🌹", "Boneka 🧸", "Surat cinta 💌"]),

    ("19. Kalau kita punya waktu luang, mau ngapain?",
     ["Nonton film 🎬", "Jalan-jalan 🚗", "Cerita berdua 💗"]),

    ("20. Apa yang membuat dedee merasa dihargai?",
     ["Diperhatikan ❤️", "Didengarkan 💕", "Diberi waktu 🥰"]),

    ("21. Suka nggak kalau abangg cerita banyak hal?",
     ["Suka banget 💗", "Suka, lanjutkan ❤️", "Asal jangan lupa waktu 😂"]),

    ("22. Kalau ada masalah, mau menyelesaikannya bersama?",
     ["Mau banget ❤️", "Pasti dong 💕", "Kita cari solusi bersama 🥰"]),

    ("23. Kenangan mana yang paling berkesan?",
     ["Pertemuan pertama ❤️", "Photobooth 📸", "Jalan bersama 💗"]),

    ("24. Apa harapan dedee untuk masa depan?",
     ["Banyak kebahagiaan ❤️", "Mencapai impian bersama 🥰", "Selalu saling mendukung 💕"]),

    ("25. Pesan terakhir untuk abangg?",
     ["I LOVE YOU ❤️", "Jangan nakal yaa 😝", "Sayang dedee terus 💗"])
]


jawaban_semua = {}

for tanya, pilihan in pertanyaan:

    st.markdown(f"### 💌 {tanya}")

    jawaban_semua[tanya] = st.radio(
        "Pilih jawaban dedee:",
        pilihan,
        key=f"jawaban_{tanya}",
        index=None
    )


# =========================
# TOMBOL KIRIM
# =========================

st.write("---")

if st.button("💖 KIRIM SEMUA JAWABAN 💖",
             use_container_width=True):

    if any(jawaban is None for jawaban in jawaban_semua.values()):

        st.warning("Sayangg, jawab semua pertanyaannya dulu yaa ❤️")

    else:
        st.balloons()

        st.success("YEAYYY! Semua jawaban dedee berhasil dikirim ❤️")

        st.header("💌 Jawaban Dedee")

        for nomor, (tanya, jawab) in enumerate(
            jawaban_semua.items(), 1
        ):
            st.write(f"**{nomor}. {tanya}**")
            st.info(jawab)

        st.markdown("""
        <div class="surat">

        Abangg senang banget sudah membaca semua jawaban dedee.

        Terima kasih sudah meluangkan waktu untuk menjawab
        semua pertanyaan dari abangg.

        Semoga kita selalu bisa saling memahami,
        menghargai, mendukung, dan membuat banyak
        kenangan indah bersama.

        <h2>I LOVE YOU SAYANGGG ❤️</h2>

        <h3>WOPYUU DEDÊE 💗</h3>

        </div>
        """, unsafe_allow_html=True)


# =========================
# PENUTUP
# =========================

st.write("---")

st.caption("Dibuat dengan ❤️ khusus untuk Dedee")
st.caption("Dari Abangg yang selalu ingin membuat Dedee tersenyum 🥰")

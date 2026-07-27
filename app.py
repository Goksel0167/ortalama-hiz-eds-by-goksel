import streamlit as st
import math

# Sayfa Ayarları
st.set_page_config(
    page_title="EDS Ortalama Hız Hesaplayıcı",
    page_icon="⏱️",
    layout="centered"
)

# Başlık ve Açıklama
st.title("⏱️ EDS (Ortalama Hız) Hesaplayıcı")
st.markdown("**Mühendis Çözümü:** Sabit mesafeyi geçen süreye bölerek hız değil, *zaman* ölçülür. Bu araç, koridoru minimum kaç dakikada geçmeniz gerektiğini hesaplar.")

# Kullanıcı Girişleri
st.header("1. Koridor Bilgileri")
col1, col2 = st.columns(2)

with col1:
    mesafe = st.number_input("Koridor Uzunluğu (km):", min_value=0.1, value=34.4, step=0.1)
with col2:
    hiz_siniri = st.number_input("Hız Sınırı (km/s):", min_value=10, value=110, step=10)

# Minimum Süre Hesaplama (Mühendis Çözümü)
if hiz_siniri > 0:
    min_sure_saat = mesafe / hiz_siniri
    min_sure_dakika_toplam = min_sure_saat * 60
    
    tam_dakika = math.floor(min_sure_dakika_toplam)
    artan_saniye = round((min_sure_dakika_toplam - tam_dakika) * 60)
    
    st.header("2. Yasal Geçiş Süresi")
    st.success(f"✅ **Minimum Geçiş Süresi:** {tam_dakika} dakika {artan_saniye} saniye")
    st.info("💡 Çıkışa bu süreden önce varırsanız ceza yazılır.")

st.divider()

# Gerçek Geçiş Kontrolü
st.header("3. Gerçek Geçiş Kontrolü")
gecen_sure_dk = st.number_input("Koridorda Geçirdiğiniz Süre (Dakika):", min_value=1.0, value=16.0, step=1.0)

if st.button("Hesapla", type="primary"):
    if gecen_sure_dk > 0:
        ortalama_hiz = mesafe / (gecen_sure_dk / 60)
        
        st.subheader("Sonuç:")
        
        col3, col4 = st.columns(2)
        col3.metric(label="Ortalama Hızınız", value=f"{ortalama_hiz:.1f} km/s")
        
        if ortalama_hiz > hiz_siniri:
            fark = ortalama_hiz - hiz_siniri
            col4.metric(label="Hız Aşımı", value=f"{fark:.1f} km/s", delta="-Ceza Riski", delta_color="inverse")
            st.error(f"⚠️ **Hız Sınırı Aşıldı!** Ortalama hızınız {ortalama_hiz:.1f} km/s. Yasal sınırın üzerindesiniz.")
        else:
            col4.metric(label="Durum", value="Güvenli", delta="Sorun Yok")
            st.success("✅ **Güvenli Geçiş:** Hız sınırları içerisindesiniz.")

# Yasal Not
st.markdown("---")
st.caption("📌 **Not:** 7574 sayılı Kanun'la (27 Şubat 2026) yüzde 10 tolerans tamamen kalkmıştır. Yerleşim yeri dışında artık 11 km/s aşımdan itibaren ceza başlıyor.")

# İmza
st.markdown(
    """
    <div style='text-align: center; margin-top: 50px; color: gray;'>
        <p>👨‍💻 <i>by Göksel Çapkın</i></p>
    </div>
    """, 
    unsafe_allow_html=True
)

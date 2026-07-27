# EDS (Ortalama Hız) Hesaplayıcı ⏱️
*by Göksel Çapkın*

Bu proje, Türkiye'deki Ortalama Hız İhlal Tespit Sistemleri (EDS) için mühendis gözüyle geliştirilmiş bir zaman ve hız hesaplama aracıdır.

Kameralar hızınızı değil, giriş ve çıkış arasındaki sürenizi ölçer. Bu uygulama, koridor uzunluğu ve hız sınırını baz alarak **minimum yasal geçiş süresini** hesaplar ve olası cezaları engellemenize yardımcı olur.

## Özellikler
- Koridor uzunluğu ve hız sınırına göre minimum geçiş süresi (dakika/saniye) hesaplama.
- Gerçek geçiş süresine göre ortalama hız hesaplama.
- 27 Şubat 2026 tarihli 7574 sayılı kanuna uygun %10 tolerans kaldırılmış güncel ceza uyarısı.

## Nasıl Kullanılır?
1. Koridor uzunluğunu (km) girin.
2. Hız sınırını (km/s) girin.
3. Çıkan "Minimum Geçiş Süresi"nden önce koridordan çıkış yapmayın.

## Kurulum (Lokal Test İçin)
```bash
pip install -r requirements.txt
streamlit run app.py
```

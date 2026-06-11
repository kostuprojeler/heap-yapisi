# 🌳 Heap Yapısı

Bu proje, verilen bir metin (`.txt`) dosyasındaki kelimelerin frekanslarını (geçiş sayılarını) hesaplayan ve standart kütüphaneler (örn. `heapq`) kullanmadan **Özel bir Heap (Öncelikli Kuyruk)** yapısı ile sıralayan bir Python konsol uygulamasıdır.

## 🚀 Özellikler

* **Özgün Veri Yapısı:** Ağaç operasyonları dış bir modül olmadan, dizi (array) tabanlı dinamik bir Heap sınıfı ile yönetilir.
* **Metin Temizleme:** Dosyadan okunan satırlardaki noktalama işaretleri ve sayılar otomatik olarak filtrelenir; büyük/küçük harf karmaşası (normalize edilerek) önlenir.
* **Canlı Süreç Takibi:** Kelimelerin ağaca eklenme, güncellenme ve yukarı/aşağı taşınma (Heapify) işlemleri adım adım terminal ekranından izlenebilir.
* **Çift Anahtarlı Dengeleme:** Düğümler tek bir değere göre değil, iki farklı kritere göre dinamik olarak dengelenir.

## ⚖️ Öncelik Kuralları

Özel Heap yapısı söküm işlemini yaparken şu iki kuralı baz alır:

1. **Birinci Anahtar (A-Z Min-Heap):** Kelimeler öncelikle ilk harflerine göre alfabetik olarak sıralanır (A harfi Z'den önceliklidir).
2. **İkinci Anahtar (Frekans Max-Heap):** Eğer ağaçtaki kelimelerin baş harfleri aynıysa, metinde daha çok tekrar eden (frekansı yüksek olan) kelime öncelik kazanır ve ağaçta daha yukarı taşınır.

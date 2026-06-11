import string
import os

class KelimeDugumu:
    def __init__(self, kelime):
        self.kelime = kelime.strip().capitalize()
        self.harf = self.kelime[0].upper()
        self.adet = 1

    def __repr__(self):
        return f"{self.kelime}({self.adet})"

def oncelikli_mi(dugum1, dugum2):
    """ 1. Alfabetik | 2. Aynı harfse, adet yüksek olan öncelikli """
    if dugum1.harf < dugum2.harf:
        return True
    elif dugum1.harf > dugum2.harf:
        return False
    else:
        return dugum1.adet > dugum2.adet

class CiftAnahtarliHeap:
    def __init__(self):
        self.heap = []
        self.adim = 1 

    def takas(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def ekle_veya_guncelle(self, kelime):
        biçimli = kelime.strip().capitalize()

        for idx, dugum in enumerate(self.heap):
            if dugum.kelime == biçimli:
                dugum.adet += 1
                print(f"[Adım {self.adim}] Güncelleme: '{biçimli}' zaten var, adedi {dugum.adet} yapıldı.")
                self.yukari_tasi(idx)
                self.asagi_tasi(idx)
                print(f"       -> Güncel Heap Dizisi: {self.heap}\n")
                self.adim += 1
                return

        yeni = KelimeDugumu(kelime)
        self.heap.append(yeni)

        son_idx = len(self.heap) - 1
        if son_idx == 0:
            konum_bilgisi = "Kök düğüm"
        elif son_idx % 2 == 1:
            konum_bilgisi = "Sol çocuk"
        else:
            konum_bilgisi = "Sağ çocuk"

        print(f"[Adım {self.adim}] Ekleme: '{biçimli}' ağaca dahil edildi ({konum_bilgisi}).")
        self.yukari_tasi(son_idx)
        print(f"       -> Güncel Heap Dizisi: {self.heap}\n")
        self.adim += 1

    def yukari_tasi(self, idx):
        while idx > 0:
            ata_idx = (idx - 1) // 2
            if oncelikli_mi(self.heap[idx], self.heap[ata_idx]):
                self.takas(idx, ata_idx)
                idx = ata_idx
            else:
                break

    def en_yuksegi_cikar(self):
        if not self.heap: return None
        if len(self.heap) == 1: return self.heap.pop()
        kok = self.heap[0]
        self.heap[0] = self.heap.pop()
        self.asagi_tasi(0)
        return kok

    def asagi_tasi(self, idx):
        uzunluk = len(self.heap)
        while (2 * idx) + 1 < uzunluk:
            sol = (2 * idx) + 1
            sag = sol + 1

            if sag < uzunluk and oncelikli_mi(self.heap[sag], self.heap[sol]):
                en_oncelikli = sag
            else:
                en_oncelikli = sol

            if oncelikli_mi(self.heap[en_oncelikli], self.heap[idx]):
                self.takas(idx, en_oncelikli)
                idx = en_oncelikli
            else:
                break

def temizle_ve_ayir(metin):
    tablo = str.maketrans(string.punctuation, ' ' * len(string.punctuation))
    return metin.translate(tablo).split()

def main():
    print("=" * 64 + "\n  Heap Yapisi\n" + "=" * 64)
    dosya_yolu = input("\nOkunacak .txt dosyasının yolunu giriniz: ").strip()

    if not os.path.exists(dosya_yolu):
        print("Dosya bulunamadı")
        return
    ozel_heap = CiftAnahtarliHeap()
    try:
        print("\n- Dosya Okunuyor -\n")
        with open(dosya_yolu, 'r', encoding='utf-8') as dosya:
            for satir in dosya:
                for kelime in temizle_ve_ayir(satir):
                    if kelime and not kelime.isdigit():
                        ozel_heap.ekle_veya_guncelle(kelime)

        print("=" * 64)
        print("--- Program Çıktısı ---")
        print("=" * 64 + "\n")

        while len(ozel_heap.heap) > 0:
            en_ust = ozel_heap.en_yuksegi_cikar()
            print(f"{en_ust.kelime}: {en_ust.adet}")

    except Exception as e:
        print(f"Hata oluştu: {e}")


if __name__ == "__main__":
    main()
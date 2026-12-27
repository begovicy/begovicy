# ORBIT · Kenetlenirken ne kadar hız fazla?

Bir örnek seç. Hız sınırı aşılıyor mu? Tahminini kontrol etmek için satırı aç.

Mesafe metre, hız saniyede santimetre cinsinden.

`hız sınırı = 20 + 0,2054 × mesafe`

<details><summary>120 m · 40 cm/s</summary>

**Sınırın altında.** 44,648 − 40 = 4,648 cm/s

</details>

<details><summary>60 m · 40 cm/s</summary>

**Sınır aşıldı.** 32,324 − 40 = -7,676 cm/s

</details>

<details><summary>60 m · 30 cm/s</summary>

**Sınırın altında.** 32,324 − 30 = 2,324 cm/s

</details>

Negatif fark o anda hızın sınırı aştığını gösterir. Bu üç örnek tüm uçuş hakkında karar vermeye yetmez. ORBIT, farklı başlangıç koşullarını ve zaman aralıklarını birlikte ele alıp hız payı için alt sınır hesaplar. Hesap yetersiz kalırsa sonuç belirsizdir.

Modelin varsayımları altında yerel çalışmada **40 saniyenin ilk 12 saniyesi** kapsandı. Kalan 28 saniye belirsiz. Bağımsız sayısal inceleme bekleniyor. GitHub’daki 9. aşama dosyaları 12 saniyelik sonucu yeniden üretmeye yetmiyor.

[Rust](https://github.com/begovicy/begovic-orbit/blob/main/src/numeric.rs#L487-L494) · [Begovic](../README.tr.md)

![Emirkan Tekin · Python, SQL, Rust · Veri doğrulama ve test otomasyonu](assets/emirkan-orbit.png)

**[LinkedIn’den iletişime geç](https://www.linkedin.com/in/emirkantekin/)** · [22 proje](docs/projects.md) · [Test raporu](verification/cli-checks.md) · [English](README.md)

İstanbul’da yaşayan bir yazılım geliştiriciyim. Python ile veri hatalarını ve performans kayıplarını yakalayan araçlar geliştiriyorum. Uzaktan çalışabileceğim junior yazılım geliştirme ve test otomasyonu pozisyonlarına ve proje bazlı işlere açığım.

## Bir test neyi yakaladı?

Frameaudit’in örnek verisinde kare süresinin 99. yüzdelik değeri **10,00 ms’den 29,65 ms’ye** çıktı. Artış %10 sınırını aştığı için araç testi durdurdu. [Örneği kendi bilgisayarında çalıştır](verification/cli-checks.md#reproduce-a-detected-regression)

## Seçili projeler

**[Frameaudit](https://github.com/begovicy/frameaudit)** · Python<br>
İki sürümün kare sürelerini karşılaştırır. Yavaşlama belirlediğin sınırı aşarsa test başarısız olur. [Örnek test](verification/cli-checks.md#reproduce-a-detected-regression)

**[Reprostamp](https://github.com/begovicy/reprostamp)** · Python<br>
Bir deneyden önceki ve sonraki dosyaları karşılaştırır. Eklenen, silinen ve değişen dosyaları listeler. [Rapor](https://github.com/begovicy/reprostamp/blob/main/docs/visual-report.png)

**[Signalprobe](https://github.com/begovicy/signalprobe)** · Node.js<br>
Birden fazla HTTP adresini kontrol eder ve sonuçları JSON biçiminde sıralar. [Kontroller](https://github.com/begovicy/signalprobe/blob/main/docs/visual-report.png)

**[Stok Atölye](https://github.com/begovicy/stok-atolye)** · Web<br>
Küçük işletmeler için stok hareketlerini kaydeder, azalan ürünleri gösterir ve CSV çıktısı verir. [Demoyu izle](https://github.com/begovicy/stok-atolye/blob/main/docs/demo.gif)

26 Aralık 2026’da Windows’ta çalıştırdığım **59 yerel testin tamamı geçti**. Rozetlerden sürüm bilgilerine, komutlara ve test listesine ulaşabilirsin.

[![frameaudit · 26 test geçti](assets/frameaudit-tests.svg)](verification/cli-checks.md) [![reprostamp · 17 test geçti](assets/reprostamp-tests.svg)](verification/cli-checks.md) [![signalprobe · 16 test geçti](assets/signalprobe-tests.svg)](verification/cli-checks.md)

## Rust ile sayısal araştırma

[BEGOVIC ORBIT](https://github.com/begovicy/begovic-orbit) projesinde, simülasyonda uzay aracının kenetlenmesini yöneten bir sinir ağını inceliyorum. Modelin sayısal varsayımları altında ilk **12 saniyede 31.829 bölgenin tamamı SAFE** olarak sınıflandırıldı. Bu süre 40 saniyelik zaman ufkunun %30’una karşılık geliyor. Bağımsız sayısal inceleme henüz tamamlanmadı. 12 saniyelik sonucu yeniden üretmek için gereken kontrol noktalarının tamamı açık depoda yer almıyor.

[Kapsam grafiği](https://github.com/begovicy/begovic-orbit/blob/main/figures/coverage.svg) · [Yeniden üretim koşulları](https://github.com/begovicy/begovic-orbit/blob/main/REPRODUCE.md) · [19 araştırma kaydı](https://github.com/begovicy/research-records/blob/main/studies/README.md) · [Kapaktaki yörüngenin verisi](docs/identity-data.json)

## Birlikte çalışalım

Kodlama ve testlerde yapay zekâ araçlarından yararlanıyorum. Projelerime örnek veriler ve tekrarlanabilir kontroller ekliyorum.

Düzenli kontrol ettiğin CSV dosyaları, aralıklı hata veren bir API veya yavaşlayan bir uygulama varsa [LinkedIn’den kısaca sorunu ve beklediğin çıktıyı yazabilirsin](https://www.linkedin.com/in/emirkantekin/).

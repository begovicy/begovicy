![Begovic · Veri kalitesi ve yazılım doğrulama](assets/begovic.svg)

[English](README.md)  ·  [22 proje](docs/projects.md)  ·  [Test sonuçları](verification/cli-checks.md)  ·  [Kapaktaki yörünge](docs/profile-design.md)

Veri hatalarını, yavaşlayan kareleri ve dosyalardaki beklenmedik değişiklikleri yakalayan araçlar geliştiriyorum. İstanbul’dayım. Uzaktan çalışabileceğim junior yazılım geliştirme ve test otomasyonu pozisyonlarına ve proje bazlı işlere açığım.

## Kenetlenirken ne kadar hız fazla?

Saniyede **40 cm** ilerleyen bir araç, simülasyonda 120 metre uzaktayken sınırın altında kalıyor. Aynı hız 60 metrede fazla. [ORBIT](https://github.com/begovicy/begovic-orbit) projesinde sinir ağının yönettiği aracı farklı başlangıç konumları ve hızları için Rust ile inceliyorum. İki ölçüm arasındaki zamanı da hesaba katıyorum.

[Üç örneği dene](docs/orbit.tr.md) · [Rust hesabı](https://github.com/begovicy/begovic-orbit/blob/main/src/numeric.rs#L487-L494) · [Tekrarlama sınırları](https://github.com/begovicy/begovic-orbit/blob/main/REPRODUCE.md)

Modelin varsayımları altında yerel çalışmada **40 saniyenin ilk 12 saniyesi** kapsandı. Kalan 28 saniye belirsiz. Bağımsız sayısal inceleme bekleniyor. GitHub’daki 9. aşama dosyaları 12 saniyelik sonucu yeniden üretmeye yetmiyor.

## Bilgisayarında deneyebileceğin araçlar

| Proje | Ne yapıyor? | Örnek |
| :--- | :--- | :--- |
| [Frameaudit](https://github.com/begovicy/frameaudit) | Kare süresindeki artışı bulur. Örnekte p99 değeri 10,00 ms’den 29,65 ms’ye çıktı. | [Testi çalıştır](verification/cli-checks.md#reproduce-a-detected-regression) |
| [Reprostamp](https://github.com/begovicy/reprostamp) | Deney öncesi ve sonrası dosya özetlerini karşılaştırır. | [Rapor](https://github.com/begovicy/reprostamp/blob/main/docs/visual-report.png) |
| [Signalprobe](https://github.com/begovicy/signalprobe) | HTTP uç noktalarını kontrol eder ve sıralı JSON çıktısı verir. | [Rapor](https://github.com/begovicy/signalprobe/blob/main/docs/visual-report.png) |
| [Stok Atölye](https://github.com/begovicy/stok-atolye) | Stok hareketlerini izler ve CSV çıktısı alır. | [Demo](https://github.com/begovicy/stok-atolye/blob/main/docs/demo.gif) |

26 Aralık 2026’da Windows üzerinde üç araçta **59 yerel test geçti**.

[18 test iş akışının durumu](docs/projects.md)

[Frameaudit · 26](verification/cli-checks.md) · [Reprostamp · 17](verification/cli-checks.md) · [Signalprobe · 16](verification/cli-checks.md) · [Araştırma arşivi](https://github.com/begovicy/research-records/blob/main/studies/README.md)

Geliştirme ve testlerde yapay zekâ araçlarından yararlanıyorum. Proje görüşmeleri için [LinkedIn’den yazabilirsin](https://www.linkedin.com/in/emirkantekin/).

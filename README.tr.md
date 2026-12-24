<a href="https://github.com/begovicy"><img src="assets/engineering-identity.svg" width="100%" alt="BEGOVIC — Açık sistemler, ölçülebilir sonuçlar"></a>

Türkiye'den bağımsız açık kaynak mühendislik çalışmaları. Sayısal yöntemler, optimizasyon motorları, tekrarlanabilir araştırma ve gerçek kullanım değeri olan yazılımlar.

[English](README.md) · [Tüm projeler](docs/projects.md) · [Katkı rehberi](CONTRIBUTING.md)

## Öne çıkan araştırma

### ORBITLAB — Yörünge dinamiği ve diferansiyel düzeltme

[![Hesaplanan yörünge ve sayısal yakınsama](https://raw.githubusercontent.com/begovicy/orbitlab/eb7848f17f0b71761ede5ee41213850f7e36d49e/docs/shooting.gif)](https://github.com/begovicy/orbitlab/blob/eb7848f17f0b71761ede5ee41213850f7e36d49e/docs/shooting.md)

Dünya-Ay kısıtlı üç cisim modelinde, bilinen bir katalog yörüngesinin değiştirilmiş başlangıç koşulları analitik durum geçiş matrisiyle düzeltiliyor. Ayrı bir DOP853 ve HYBR uygulamasıyla sayısal karşılaştırma yapılıyor.

| Ölçülen sonuç | Değer |
| :--- | ---: |
| İlk tam periyot konum kapanma hatası | 3,36 × 10⁻² LU |
| Düzeltme sonrası konum kapanma hatası | 8,51 × 10⁻¹¹ LU |
| Newton güncellemesi | 3 |
| Kayıtlı sürümde yerel test | 44 başarılı |

Bu deney, idealize edilmiş matematiksel modeldeki yakınsamayı gösterir. Gerçek uzay aracı ölçümü veya operasyonel uçuş doğruluğu değildir.

[Kaynak kod](https://github.com/begovicy/orbitlab) · [Yöntem ve sınırlamalar](https://github.com/begovicy/orbitlab/blob/eb7848f17f0b71761ede5ee41213850f7e36d49e/docs/shooting.md) · [Ham sonuçlar](https://github.com/begovicy/orbitlab/blob/eb7848f17f0b71761ede5ee41213850f7e36d49e/benchmarks/shooting-verification.json)

## Araştırma alanları

- **Fiziksel sistemler:** [Orbitlab](https://github.com/begovicy/orbitlab), [Planar Estimation](https://github.com/begovicy/planar-estimation), [Prometheus Thermal](https://github.com/begovicy/prometheus-thermal), [Circuit Lab](https://github.com/begovicy/circuit-lab).
- **Veri ve araştırma altyapısı:** [Evaldelta](https://github.com/begovicy/evaldelta), [Meridian](https://github.com/begovicy/meridian-lab), [Reprostamp](https://github.com/begovicy/reprostamp), [Fieldwork](https://github.com/begovicy/fieldwork), [Genesis Survival](https://github.com/begovicy/genesis-survival).
- **Güvenilirlik ve performans:** [Frameaudit](https://github.com/begovicy/frameaudit), [Signalprobe](https://github.com/begovicy/signalprobe), [Envshape](https://github.com/begovicy/envshape).
- **Kaynak planlama ve yerel yazılımlar:** [Vardiya](https://github.com/begovicy/vardiya), [Rainwater Balance](https://github.com/begovicy/rainwater-balance), [Hane](https://github.com/begovicy/hane), [Stok Atölye](https://github.com/begovicy/stok-atolye), [Belge](https://github.com/begovicy/belge), [File Twin](https://github.com/begovicy/file-twin), [Caption Workbench](https://github.com/begovicy/caption-workbench).

## Çalışma ilkeleri

Açık kaynak kod, doğrulanabilir sonuçlar, yeniden üretilebilir deneyler, açık sınırlamalar ve gerçek kullanıcı ihtiyaçları. Yerel test sonuçları bağımsız dış inceleme veya güvenlik sertifikası yerine geçmez. Mevcut yazılımlar erken aşamadadır.

[Proje dizini ve test bağlantıları](docs/projects.md) · [Görselin üretim yöntemi](docs/profile-design.md)

[Kalite yol haritası](QUALITY.md) | [25 Aralık 2026 doğrulama kaydı](verification/2026-12-25.md) | [Onceki profil ve surumler](https://github.com/begovicy/begovicy/blob/b7fe475/README.tr.md)

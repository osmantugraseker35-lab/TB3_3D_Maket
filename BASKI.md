[English](#english) · [Türkçe](#turkce)

<a id="english"></a>

# FDM print settings

Pick one file format per row. For PrusaSlicer open the 3MF file and check the object settings against the table. If you use the STL, enter the settings by hand. For quantities and assembly order see the [README](README.md).

Test profile: PrusaSlicer 2.9.8, 0.4 mm nozzle, 0.12 mm layers including the first layer, 100% scale, 3 walls, 5 bottom and top layers, 15% infill. Each file was sliced separately in a 180 × 180 × 180 mm volume. Where support is on, the threshold is 35° and the top contact distance 0.2 mm. Brim values are in mm.

**Set infill to 100% by hand** in the slicer for `1_govde_ust`, `2_govde_alt`. The 3MF files are saved with 15%.

| STL | 3MF | Brim | Support | Walls | Adjustment |
|---|---|---:|---|---|---|
| [10_pimler_sonda](renksiz_STL/10_pimler_sonda.stl) | [3MF](PrusaSlicer/10_pimler_sonda.3mf) | 5 | Off | Arachne | Fine detail |
| [11_stand_tabani](renksiz_STL/11_stand_tabani.stl) | [3MF](PrusaSlicer/11_stand_tabani.3mf) | 0 | Off | Arachne | — |
| [1_govde_ust](renksiz_STL/1_govde_ust.stl) | [3MF](PrusaSlicer/1_govde_ust.3mf) | 0 | Off | Arachne | Fine detail |
| [2_govde_alt](renksiz_STL/2_govde_alt.stl) | [3MF](PrusaSlicer/2_govde_alt.3mf) | 0 | Off | Arachne | — |
| [3_kanat_sol](renksiz_STL/3_kanat_sol.stl) | [3MF](PrusaSlicer/3_kanat_sol.3mf) | 7 | On | Arachne | — |
| [4_kanat_sag](renksiz_STL/4_kanat_sag.stl) | [3MF](PrusaSlicer/4_kanat_sag.3mf) | 7 | On | Arachne | — |
| [5_kuyruk](renksiz_STL/5_kuyruk.stl) | [3MF](PrusaSlicer/5_kuyruk.3mf) | 5 | Off | Arachne | Fine detail |
| [6_pervane](renksiz_STL/6_pervane.stl) | [3MF](PrusaSlicer/6_pervane.3mf) | 0 | Off | Arachne | Fine detail |
| [7_burun_takimi](renksiz_STL/7_burun_takimi.stl) | [3MF](PrusaSlicer/7_burun_takimi.3mf) | 5 | On | Arachne | — |
| [8_ana_takim_sol](renksiz_STL/8_ana_takim_sol.stl) | [3MF](PrusaSlicer/8_ana_takim_sol.3mf) | 5 | On | Arachne | — |
| [9_ana_takim_sag](renksiz_STL/9_ana_takim_sag.stl) | [3MF](PrusaSlicer/9_ana_takim_sag.3mf) | 5 | On | Arachne | — |

Choose your own printer and filament profile. Centre on the bed and check the first layer, supports and joints in the preview. Physical printing and assembly have not been tried. Print one small joint pair first.

These settings apply to the ready-made print files in the repository. Running the source scripts again may undo the STL fixes.

---

<a id="turkce"></a>

# FDM baskı ayarları

Her satırdan bir dosya biçimi seçin. PrusaSlicer için 3MF dosyasını açın ve nesne ayarlarını tablodan kontrol edin. STL kullanıyorsanız ayarları elle girin. Adetler ve montaj sırası için [README](README.md) dosyasına bakın.

Deneme profili PrusaSlicer 2.9.8, 0,4 mm uç, ilk katman dahil 0,12 mm katman, %100 ölçek, 3 duvar, 5 alt ve üst katman, %15 dolgu. Her dosya 180 × 180 × 180 mm hacimde ayrı dilimlendi. Destek açık olanlarda eşik 35°, üst temas mesafesi 0,2 mm. Kenarlık değerleri mm cinsindendir.

**Şu parçalarda dilimleyicide dolguyu elle %100 yapın:** `1_govde_ust`, `2_govde_alt`. 3MF dosyaları %15 ile kayıtlıdır.

| STL | 3MF | Kenarlık | Destek | Duvar | Düzenleme |
|---|---|---:|---|---|---|
| [10_pimler_sonda](renksiz_STL/10_pimler_sonda.stl) | [3MF](PrusaSlicer/10_pimler_sonda.3mf) | 5 | Kapalı | Arachne | İnce detay |
| [11_stand_tabani](renksiz_STL/11_stand_tabani.stl) | [3MF](PrusaSlicer/11_stand_tabani.3mf) | 0 | Kapalı | Arachne | — |
| [1_govde_ust](renksiz_STL/1_govde_ust.stl) | [3MF](PrusaSlicer/1_govde_ust.3mf) | 0 | Kapalı | Arachne | İnce detay |
| [2_govde_alt](renksiz_STL/2_govde_alt.stl) | [3MF](PrusaSlicer/2_govde_alt.3mf) | 0 | Kapalı | Arachne | — |
| [3_kanat_sol](renksiz_STL/3_kanat_sol.stl) | [3MF](PrusaSlicer/3_kanat_sol.3mf) | 7 | Açık | Arachne | — |
| [4_kanat_sag](renksiz_STL/4_kanat_sag.stl) | [3MF](PrusaSlicer/4_kanat_sag.3mf) | 7 | Açık | Arachne | — |
| [5_kuyruk](renksiz_STL/5_kuyruk.stl) | [3MF](PrusaSlicer/5_kuyruk.3mf) | 5 | Kapalı | Arachne | İnce detay |
| [6_pervane](renksiz_STL/6_pervane.stl) | [3MF](PrusaSlicer/6_pervane.3mf) | 0 | Kapalı | Arachne | İnce detay |
| [7_burun_takimi](renksiz_STL/7_burun_takimi.stl) | [3MF](PrusaSlicer/7_burun_takimi.3mf) | 5 | Açık | Arachne | — |
| [8_ana_takim_sol](renksiz_STL/8_ana_takim_sol.stl) | [3MF](PrusaSlicer/8_ana_takim_sol.3mf) | 5 | Açık | Arachne | — |
| [9_ana_takim_sag](renksiz_STL/9_ana_takim_sag.stl) | [3MF](PrusaSlicer/9_ana_takim_sag.3mf) | 5 | Açık | Arachne | — |

Kendi yazıcı ve filament profilinizi seçin. Tablaya ortalayıp önizlemede ilk katmanı, destekleri ve geçmeleri kontrol edin. Fiziksel baskı ve montaj denenmedi. Önce küçük bir geçme çifti basın.

Bu ayarlar depodaki hazır baskı dosyaları için geçerlidir. Kaynak betikleri yeniden çalıştırmak STL düzeltmelerini geri alabilir.

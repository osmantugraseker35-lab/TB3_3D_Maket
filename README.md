[English](#english) · [Türkçe](#turkce)

![genel](render_34_on.png)
![stand](render_stand.png)
![burun](render_yakin_1.png)
![kuyruk](render_yakin_2.png)

![parçalar](render_parcalar.png)
![geçmeler](render_montaj.png)

<a id="english"></a>

# Bayraktar TB3 3D-printable model

> **Before printing** · [Current per-part settings and 3MF files](BASKI.md). If the orientation, support or brim advice below differs, use the current table.

A 1:72 static display model of the Baykar Bayraktar TB3 unmanned aircraft. Not an official product; drawn as a hobby. It shows the exterior only. It has not been printed or tried yet.

The wings are unfolded and the pylons empty. The model stands on the stand on its three wheels.

## Details

In the print (STL):

- Broad nose with a sharp chine along its lower edge and spine dome, engine cowling and air inlet, belly cooler duct
- Two-window camera ball under the nose, vaned nose probe, two small sensors
- Single seam on the sides, double latch points, three dots on the nose, small grille on the left side
- Two cross split lines on the back, engine cowling joint, spine and belly antennas
- Groove and two hinges at the fold, flap and aileron gaps, hinge fairings under the wing, empty pylons, wing tip camera housings
- Twin tail booms, inverted V tail, rudder hinge line, two horizontal splits and hinge lugs, actuator covers on the inner face, small fins under the booms, top antenna
- Number PT-4 recessed 0.3 mm on the tail (letter height 2.2 mm; larger than scale so it can be read)
- 3-blade pusher propeller (rear face of the blades sloped)
- Tricycle landing gear: double legs, scissors, rims with hubs

In the colour files only (OBJ/GLB):

- Flag, colour of the PT-4 number, roundels, red bands on the booms, red stripe at the cowling joint
- "DİKKAT PERVANE / DANGER PROPELLER" lettering on the outer face of the booms between two bands (letters 1 mm, too small to print)
- Dark strip on wing and tail leading edges, white blade tips, tyres, dark camera glass (the camera ball itself is body grey)

## Size

Span about 195 mm (real 14 m), nose to boom tip about 117 mm (real 8.35 m, without nose probe). The stand base is 92 x 58 x 8 mm. The wheels sit in three 0.6 mm deep sockets in the base; the camera ball stays 6.6 mm above the base.

## Parts

| File (renksiz_STL) | Part | Face on the bed |
|---|---|---|
| 1_govde_ust | upper fuselage, wing roots, tail booms | cut face |
| 2_govde_alt | lower fuselage, camera ball | cut face (upside down) |
| 3_kanat_sol, 4_kanat_sag | outer wings | fold face (stand upright) |
| 5_kuyruk | inverted V tail, one piece | trailing edge |
| 6_pervane | 3-blade propeller | front face |
| 7_burun_takimi | nose landing gear | side face |
| 8_ana_takim_sol, 9_ana_takim_sag | main landing gear legs (the two are identical) | side face |
| 10_pimler_sonda | 2 fuselage keys, propeller shaft, nose probe (four bodies in one file) | side face |
| 11_stand_tabani | base, three wheel sockets | underside |

Parts are already in print orientation inside the STL files; do not rotate them.

## Printing

- FDM, 0.4 mm nozzle, 0.12 mm layers, 3 walls, 15% infill (100% on `1_govde_ust` and `2_govde_alt`), supports on only for `3_kanat_sol`, `4_kanat_sag`, `7_burun_takimi`, `8_ana_takim_sol`, `9_ana_takim_sag`, off for all other parts ([BASKI.md](BASKI.md)).
- Print 1_govde_ust and 2_govde_alt at 100% infill. With low infill the centre of gravity moves over the main wheels and the model sits on its tail.
- The wings print upright (80 mm tall, thin). Use at least a 5 mm brim and print the outer wall slowly (20-30 mm/s).
- Use a brim on the propeller, landing gear and small pins too.
- The tail prints on its trailing edge, so the layers of the forks run along the leg and do not break easily.
- The finest details (lines, wing trailing edge) are between 0.4 and 0.6 mm; keep thin wall detection on.
- The thinnest wall around joint sockets is about 0.6 mm; only at the mouth of the nose probe socket does it drop locally to 0.5 mm, and at the edge of chamfered socket mouths to 0.4 mm. Where the recessed number is, the tail stays 0.9 mm.
- The booms print lying down together with the upper fuselage.

## Joints

All joints were drawn with 0.13 mm clearance on each side. If tight, sand the pin lightly and fix small parts with a drop of glue.

- The left wing has a wide pin at the front and a narrow one at the back; the right wing has two equal pins. A wing cannot be turned upside down or front to back and fitted on the other side. Glue the wings to their pins.
- The keys and propeller shaft have a square section with a clipped corner.
- The front lower corner of the tail tongues is chamfered; the end of the tongues coming out under the boom looks like a ventral fin.

## Assembly

1. Fit the two keys into the slots on the top face of the lower fuselage, then close the upper fuselage and glue.
2. Fit the nose probe to the tip of the nose; it enters the socket only with its vane lug on top. Glue it.
3. Fit the propeller shaft behind the engine and slide the propeller onto the shaft.
4. Lower the tail vertically onto the booms, black edges facing forward.
5. Push the wings onto the pins on the fold face from the side and glue; the rounded leading edge faces forward.
6. Fit and glue the nose gear under the fuselage and the main gear under the wing roots. The gear fits one way only: on the nose gear the light faces forward and the scissor backward; on the main gear the long brace faces forward. The two main gear legs are identical.
7. Lower the aircraft onto the base so the three wheels sit in their sockets. If you do not want it to move, put a drop of glue on the wheels.

The weight of the aircraft is carried by the three gear legs. The main struts are 1.5 mm at their thinnest, braces and scissors 0.85 mm, gear pins 1.5 mm thick; watch the braces when removing. With the two fuselage parts printed solid, the centre of gravity is about 5 mm ahead of the main wheels (12% of the load falls on the nose wheel, and the model does not tip over unless tilted back about 15 degrees; this is a calculation, not printed or tried).

## Uncertainties

- The only official dimensions are span, length and height. Fuselage sections, wing chord, dihedral, tail dimensions and landing gear positions were scaled by eye from photos. No dimensioned top view was found.
- The propeller diameter (taken as 2.0 m) could not be verified. The blade count was counted as 3 from photos. Blade twist was imitated on the rear face only, so it can be printed.
- The boom spacing (2.3 m) was chosen so the propeller does not touch the booms.
- The number and position of pylons (3 per wing) could not be verified.
- Positions of antennas, panel hatches, hinge fairings and air inlets are approximate.
- The tail number was taken from aircraft PT-4 in TCG Anadolu photos. In that frame PT-4 has a compartment under a boom and stores under the wing; neither was added. The numbers and markings of series aircraft in service could not be found; the external difference between PT and series aircraft could not be verified.
- Company marks on the booms and other lettering were not added.

## Sources

Entry into service: MSB announced that TB3 entered the Land Forces inventory (September 2025; a new delivery in July 2026).

- https://www.hurriyetdailynews.com/bayraktar-tb3-drone-inducted-into-turkish-army-213248
- https://www.savunmasanayist.com/tskya-bayraktar-tb3-teslimati/
- Dimensions: https://baykartech.com/en/uav/bayraktar-tb3/
- Photos (viewed only, not copied): https://commons.wikimedia.org/wiki/Category:Bayraktar_TB3 and Baykar's TB3 page
- The long probe on the nose: Commons "Bayraktar TB3 on the runway of TCG Anadolu - 1.jpg", "Drone tb3 et armement au Bourget 2025.jpg" and the close-up on the Baykar page
- Side dots and hatch positions: "Drone tb3 et armement au Bourget 2025.jpg"; tail hinges and inner covers: "Baykar Bayraktar TB3 Teknofest 2025.jpg"

## Regenerating

    python tb3.py .
    blender --background --factory-startup --python tb3_blender.py -- .

Python needs `manifold3d` and `numpy`. The lettering uses Arial Bold from Windows.

## License

Code is MIT (LICENSE), models and images are CC BY 4.0 (LICENSE-MODELS).

---

<a id="turkce"></a>

# Bayraktar TB3 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

Baykar Bayraktar TB3 insansız hava aracının 1:72 ölçekli durağan sergi maketi. Resmî ürün değildir, hobi amaçlı çizilmiştir. Yalnız dış görünüşü gösterir. Henüz basılıp denenmedi.

Kanatlar açık, askılar boştur. Maket standda üç tekerleğinin üstünde durur.

## Ayrıntılar

Baskıda çıkanlar (STL):

- Alt kenarında keskin bel çizgisi olan yayvan burun ve sırt kubbesi, motor kaportası ve hava ağzı, karın soğutucu kanalı
- Burun altında iki pencereli kamera küresi, kanatlı burun sondası, iki küçük algılayıcı
- Yanlarda tek ek yeri, çift mandal noktaları, burunda üç nokta, sol yanda küçük ızgara
- Sırtta iki enine ayrım çizgisi, motor kaportası birleşim yeri, sırt ve karın antenleri
- Katlanma yerinde oluk ve iki menteşe, flap ve kanatçık ayrımları, kanat altı menteşe kaportaları, boş askılar, kanat ucu kamera yuvaları
- İkiz kuyruk kirişi, ters V kuyruk, dümen menteşe hattı, iki yatay ayrım ve menteşe kulakları, iç yüzde eyleyici kapakları, kiriş altı küçük yüzgeçler, tepe anteni
- Kuyrukta 0,3 mm oyuk PT-4 numarası (harf yüksekliği 2,2 mm; okunsun diye ölçeğinden büyük)
- 3 palalı itici pervane (palaların arka yüzü eğimli)
- Üç tekerli iniş takımı: çift bacak, makas, göbekli jant

Yalnız renkli dosyalarda (OBJ/GLB):

- Bayrak, PT-4 numarasının rengi, kokartlar, kirişlerdeki kırmızı bantlar, kaporta birleşimindeki kırmızı şerit
- Kirişlerin dış yüzünde iki bant arasında "DİKKAT PERVANE / DANGER PROPELLER" yazısı (harf 1 mm, baskıda çıkmayacak kadar küçük)
- Kanat ve kuyruk hücum kenarlarındaki koyu şerit, pala ucu beyazı, lastikler, koyu kamera camı (kamera topunun kendisi gövde grisi)

## Ölçü

Açıklık yaklaşık 195 mm (gerçeği 14 m), burundan kiriş ucuna yaklaşık 117 mm (gerçeği 8,35 m, burun sondası hariç). Stand tabanı 92 x 58 x 8 mm. Tekerlekler tabandaki 0,6 mm derinliğinde üç yuvaya oturur; kamera topu tabandan 6,6 mm yukarıda kalır.

## Parçalar

| Dosya (renksiz_STL) | Parça | Tablaya gelen yüz |
|---|---|---|
| 1_govde_ust | gövde üstü, kanat kökleri, kuyruk kirişleri | kesim yüzü |
| 2_govde_alt | gövde altı, kamera küresi | kesim yüzü (ters) |
| 3_kanat_sol, 4_kanat_sag | dış kanatlar | katlanma yüzü (dik durur) |
| 5_kuyruk | ters V kuyruk, tek parça | firar kenarı |
| 6_pervane | 3 palalı pervane | ön yüz |
| 7_burun_takimi | burun iniş takımı | yan yüz |
| 8_ana_takim_sol, 9_ana_takim_sag | ana iniş takımları (ikisi aynıdır) | yan yüz |
| 10_pimler_sonda | 2 gövde kaması, pervane mili, burun sondası (tek dosyada dört cisim) | yan yüz |
| 11_stand_tabani | taban, üç tekerlek yuvası | alt yüz |

Parçalar STL içinde baskı yönünde durur, döndürmeyin.

## Baskı

- FDM, 0,4 mm nozül, 0,12 mm katman, 3 duvar, %15 dolgu (`1_govde_ust` ve `2_govde_alt` %100), destek yalnız `3_kanat_sol`, `4_kanat_sag`, `7_burun_takimi`, `8_ana_takim_sol`, `9_ana_takim_sag` için açık, diğer parçalarda kapalı ([BASKI.md](BASKI.md)).
- 1_govde_ust ve 2_govde_alt parçalarını %100 dolguyla basın. Az dolguyla basılırsa ağırlık merkezi ana tekerleklerin üstüne kayar ve maket kuyruğuna oturur.
- Kanatlar dik basılır (80 mm yüksek, ince). En az 5 mm kenar eteği (brim) kullanın ve dış duvarı yavaş basın (20-30 mm/s).
- Pervane, iniş takımları ve küçük pimlerde de brim kullanın.
- Kuyruk firar kenarı üstünde basılır, böylece çatalların katmanları bacak boyunca uzanır ve kolay kırılmaz.
- En ince ayrıntılar (çizgiler, kanat firar kenarı) 0,4 ile 0,6 mm arasındadır; ince duvar algılama açık olsun.
- Geçme yuvalarının çevresinde en ince cidar yaklaşık 0,6 mm; yalnız burun sondası yuvasının ağzında yerel olarak 0,5 mm'ye, pahlı yuva ağızlarının kenarında 0,4 mm'ye iner. Oyuk numaranın olduğu yerde kuyruk 0,9 mm kalır.
- Kirişler gövde üstüyle birlikte yatık basılır.

## Geçmeler

Bütün geçmeler her yanda 0,13 mm boşlukla çizildi. Sıkı gelirse pimi hafifçe zımparalayın, küçük parçaları bir damla yapıştırıcıyla sabitleyin.

- Sol kanatta önde geniş, arkada dar pim; sağ kanatta iki eşit pim vardır. Bir kanat baş aşağı ya da ön-arka ters çevrilip karşı tarafa takılamaz. Kanatları pimlerine yapıştırın.
- Kamalar ve pervane mili köşesi kırık kare kesitlidir.
- Kuyruk dillerinin ön alt köşesi pahlıdır; dillerin kirişin altından çıkan ucu karın yüzgeci gibi görünür.

## Montaj

1. Gövde altının üst yüzündeki yuvalara iki kamayı takın, gövde üstünü kapatıp yapıştırın.
2. Burun sondasını burun ucuna takın; yuvaya yalnız kanatlı çıkıntısı üstteyken girer, yapıştırın.
3. Pervane milini motorun arkasına takın, pervaneyi mile geçirin.
4. Kuyruğu kirişlerin üstünden dikey indirin, siyah kenarlar öne bakar.
5. Kanatları katlanma yüzündeki pimlere yandan itip yapıştırın; yuvarlak hücum kenarı öne bakar.
6. Burun takımını gövde altına, ana takımları kanat köklerinin altına takıp yapıştırın. Takımlar tek yönde oturur: burun takımında far öne, makas arkaya; ana takımlarda uzun payanda öne bakar. İki ana takım aynıdır.
7. Uçağı tabana indirin, üç tekerlek yuvalarına otursun. Yerinden oynamasın isterseniz tekerleklere birer damla yapıştırıcı koyun.

Uçağın ağırlığını üç takım bacağı taşır. Ana dikmelerin en ince yeri 1,5 mm, payanda ve makasların 0,85 mm, takım pimleri 1,5 mm kalınlığındadır; sökerken payandalara dikkat edin. İki gövde parçası dolu basıldığında ağırlık merkezi ana tekerleklerin yaklaşık 5 mm önündedir (burun tekerine yükün %12'si biner, maket yaklaşık 15 derece arkaya yatırılmadan devrilmez; bu hesaptır, basılıp denenmedi).

## Emin olunmayanlar

- Resmî ölçülerden yalnız açıklık, boy ve yükseklik var. Gövde kesitleri, kanat veteri, dihedral, kuyruk ölçüleri ve iniş takımı yerleri fotoğraflardan göz kararı oranlandı. Üstten ölçülü bir görünüş bulunamadı.
- Pervane çapı (2,0 m alındı) doğrulanamadı. Pala sayısı fotoğraflardan 3 olarak sayıldı. Pala burulması basılabilsin diye yalnız arka yüzde taklit edildi.
- Kiriş aralığı (2,3 m) pervane kirişlere değmeyecek şekilde seçildi.
- Askıların sayısı ve yeri (her kanatta 3) doğrulanamadı.
- Antenlerin, panel kapaklarının, menteşe kaportalarının ve hava ağızlarının yerleri yaklaşıktır.
- Kuyruk numarası TCG Anadolu fotoğraflarındaki PT-4 uçağından alındı. O karede PT-4 üzerinde kiriş altında bir bölme ve kanat altında yük var; ikisi de konmadı. Envanterdeki seri uçakların numarası ve işaretleri bulunamadı; PT ile seri uçak arasındaki dış fark doğrulanamadı.
- Kirişlerdeki firma işaretleri ve diğer yazılar konmadı.

## Kaynaklar

Envantere giriş: MSB, TB3'ün Kara Kuvvetleri envanterine alındığını açıkladı (Eylül 2025; Temmuz 2026'da yeni teslimat).

- https://www.hurriyetdailynews.com/bayraktar-tb3-drone-inducted-into-turkish-army-213248
- https://www.savunmasanayist.com/tskya-bayraktar-tb3-teslimati/
- Ölçüler: https://baykartech.com/en/uav/bayraktar-tb3/
- Fotoğraflar (yalnız bakıldı, kopyalanmadı): https://commons.wikimedia.org/wiki/Category:Bayraktar_TB3 ve Baykar'ın TB3 sayfası
- Burundaki uzun sonda: Commons "Bayraktar TB3 on the runway of TCG Anadolu - 1.jpg", "Drone tb3 et armement au Bourget 2025.jpg" ve Baykar sayfasındaki yakın çekim
- Yan noktalar ve kapak yerleri: "Drone tb3 et armement au Bourget 2025.jpg"; kuyruk menteşeleri ve iç kapaklar: "Baykar Bayraktar TB3 Teknofest 2025.jpg"

## Yeniden üretme

    python tb3.py .
    blender --background --factory-startup --python tb3_blender.py -- .

Python için `manifold3d` ve `numpy` gerekir. Yazılar Windows'taki Arial Bold'dan alınır.

## Lisans

Kod MIT (LICENSE), modeller ve görseller CC BY 4.0 (LICENSE-MODELS).

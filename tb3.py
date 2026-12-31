"""Bayraktar TB3 - 1:72 basilabilir maket.
Olculer: aciklik 14 m, boy 8.35 m, yukseklik 2.6 m (Baykar). Siluet ve ayrinti yerleri Wikimedia Commons
ve baykartech.com fotograflarindan oranlandi. s: burun ucundan geriye metre, z: tekerlek altindan metre.
Calistirma: python tb3.py <klasor>"""
import os, sys
import numpy as np
from ortak import *

S = 1000.0 / 72.0
X = lambda s: -s * S
Z = lambda z: z * S
ZK = 1.12                       # govde alt/ust ayrimi
ZS = Z(ZK)
ZB = ZS - 1.0                   # kanat alt yuzu (kokte)
YK = Z(1.35)                    # katlanma cizgisi
DIH = 3.0                       # dis kanat dihedrali
YB = Z(1.15)                    # kuyruk kirisi ekseni
ZT = Z(1.365)                    # kuyrugun kirise oturdugu duz yuz
TE = 8.15                       # kuyruk firar kenari
YER = -0.09                     # tekerlek alti
I = np.eye(3)
TUM = box([-999, -999, -999], [999, 999, 999])

yanlar = lambda m: m + m.mirror([0, 1, 0])
xz = lambda pts: [(X(s), Z(z)) for s, z in pts]
yan = lambda pts, y0=-40, y1=40: prism_xz(xz(pts), y0, y1)


def cizgi(pts, en=0.42):
    kare = lambda p: CrossSection.square([en, en]).translate([p[0] - en/2, p[1] - en/2])
    c = [CrossSection.batch_hull([kare(a), kare(b)]) for a, b in zip(pts, pts[1:])]
    out = c[0]
    for q in c[1:]:
        out = out + q
    return out


def yan_cizgi(pts, en=0.42):            # yandan gorunuste (s,z), iki yuze de
    return cizgi(xz(pts), en).extrude(80).rotate([90, 0, 0]).translate([0, 40, 0])


def ust_cizgi(pts, en=0.42):            # ustten gorunuste (s, y metre)
    return cizgi([(X(s), y*S) for s, y in pts], en).extrude(60).translate([0, 0, -10])


# ------------------------------------------------------------ govde
def loft(tablo, d=0.0, n=130, seg=88):
    """tablo: (s, yari_en, z_alt, z_genis, z_ust) metre; ust yari elips, alt yari yassi"""
    return _orgu(tablo, d, n, seg, None)


# govde kesitinin yarisi: (yari_en orani, yukseklik orani); bel cizgisi kosede
UST_YARI = [(1, 0), (.95, .07), (.87, .24), (.78, .44), (.68, .63), (.56, .80), (.41, .92), (.22, .98), (0, 1)]
ALT_YARI = [(0, 1), (.62, 1), (.75, .96), (.85, .80), (.94, .42), (1, 0)]


def _sik(p, k=4):
    p = np.array(p, float)
    return np.vstack([a + (b - a)*np.arange(k)[:, None]/k for a, b in zip(p, p[1:])] + [p[-1:]])


def bel_govde(tablo, d=0.0, n=140):
    u, a = _sik(UST_YARI), _sik(ALT_YARI)
    sag = np.vstack([np.column_stack([a[:-1, 0], -a[:-1, 1]]), u])       # alttan uste
    halka = np.vstack([sag, np.column_stack([-sag[1:-1, 0], sag[1:-1, 1]])[::-1]])
    return _orgu(tablo, d, n, len(halka), halka)


def _orgu(tablo, d, n, seg, halka):
    t = np.array(sorted(tablo, key=lambda r: -r[0]), float)
    xs = -t[:, 0]*S
    xi = np.linspace(xs[0], xs[-1], n)
    w, zb, zw, zt = (pchip(xs, t[:, k]*S, xi) for k in range(1, 5))
    a = np.linspace(0, 2*np.pi, seg, endpoint=False)
    c, s = np.cos(a), np.sin(a)
    V = []
    for i, x in enumerate(xi):
        if halka is None:
            e = np.where(s >= 0, 2.15, 3.4)
            y = (w[i] - d) * np.sign(c)*np.abs(c)**(2/e)
            r = np.where(s >= 0, zt[i] - d - zw[i], zw[i] - zb[i] - d)
            z = zw[i] + r*np.sign(s)*np.abs(s)**(2/e)
        else:
            y = (w[i] - d)*halka[:, 0]
            z = zw[i] + np.where(halka[:, 1] >= 0, zt[i] - d - zw[i], zw[i] - zb[i] - d)*halka[:, 1]
        V.append(np.column_stack([np.full(seg, x), y, z]))
    V = np.vstack(V).astype(np.float32)
    F = []
    for i in range(n - 1):
        for j in range(seg):
            p, q = i*seg + j, i*seg + (j+1) % seg
            F += [[p, q, q + seg], [p, q + seg, p + seg]]
    b = (n-1)*seg
    for j in range(1, seg - 1):
        F += [[0, j + 1, j], [b, b + j, b + j + 1]]
    F = np.array(F, np.uint32)
    m = Manifold(Mesh(vert_properties=V, tri_verts=F))
    if m.is_empty() or m.volume() < 0:
        m = Manifold(Mesh(vert_properties=V, tri_verts=F[:, ::-1].copy()))
    assert m.volume() > 0, "loft bozuk"
    return m


GT = [(0.00, .17, .905, .99, 1.08), (0.08, .24, .895, .985, 1.13), (0.25, .33, .875, .98, 1.22),
      (0.50, .43, .855, .98, 1.36), (0.80, .51, .845, .98, 1.49), (1.20, .58, .835, .98, 1.60),
      (1.70, .63, .83, .985, 1.67), (2.30, .64, .83, .99, 1.70), (2.90, .62, .83, 1.00, 1.705),
      (3.40, .56, .84, 1.04, 1.69), (4.00, .43, .88, 1.13, 1.63), (4.50, .29, 1.03, 1.32, 1.62),
      (4.76, .24, 1.22, 1.48, 1.70)]
GOV = bel_govde(GT)
# motor kaportasi ve karin radyator kanali
KT = [(3.45, .10, 1.45, 1.54, 1.64), (3.75, .27, 1.30, 1.55, 1.82), (4.30, .33, 1.25, 1.55, 1.83),
      (4.76, .25, 1.25, 1.50, 1.74)]
KAPORTA = loft(KT, 0, 60, 56)
KANAL = loft([(3.05, .14, .80, .92, 1.10), (3.30, .28, .70, .90, 1.10), (4.10, .29, .70, .92, 1.20),
              (4.55, .17, .96, 1.12, 1.30)], 0, 50, 48)
govde_tam = GOV + KAPORTA + KANAL

# hava agizlari
agiz = (prism_yz([(-1.3, Z(1.64)), (1.3, Z(1.64)), (1.3, Z(1.67)), (0, Z(1.67) + 1.3), (-1.3, Z(1.67))], X(3.74), X(3.45))   # tavan 45 derece
        + yan([(3.00, .74), (3.34, .74), (3.34, .90), (3.00, .90)], -Z(.19), Z(.19))
        + yanlar(yan([(3.85, 1.36), (4.20, 1.40), (4.20, 1.52), (3.85, 1.50)], Z(.33), 40)
                 ^ (TUM - bel_govde(GT, .9, 60) - KAPORTA.translate([0, -.9, 0]))))
govde_tam = govde_tam - agiz

# panel cizgileri
kabuk = govde_tam - (bel_govde(GT, .32) + KAPORTA.translate([0, 0, -.32]))
# yanlar duz: tek ek yeri, mandal noktalari, solda kucuk izgara
oluk = yan_cizgi([(.55, 1.17), (1.5, 1.22), (3.0, 1.24)], .4)
mandal = CrossSection()
cift = [(s_, z_) for s_ in (.62, .98, 1.12, 1.55, 1.70, 2.15, 2.30, 2.75) for z_ in (1.05, 1.12)]
for s_, z_ in cift + [(.40, 1.06), (.40, 1.14), (.50, 1.01)]:      # burun yaninda uc nokta
    mandal = mandal + CrossSection.circle(.36, 12).translate([X(s_), Z(z_)])
oluk = oluk + mandal.extrude(80).rotate([90, 0, 0]).translate([0, 40, 0])
izgara = union([yan_cizgi([(s_, 1.28), (s_ + .03, 1.40)], .42) for s_ in (2.62, 2.72, 2.82, 2.92)])
oluk = oluk + (izgara ^ box([-999, 0, -999], [999, 999, 999]))
ust_oluk = union([box([X(s_) - .2, -40, ZS + .5], [X(s_) + .2, 40, 40]) for s_ in (2.40, 3.30)])
govde_tam = govde_tam - (kabuk ^ (oluk + ust_oluk))
# motor kaportasi birlesim yeri
dilim_k = box([X(3.80) - .22, -40, 0], [X(3.80) + .22, 40, 40])
kap_oluk = ((KAPORTA - loft(KT, .32, 60, 56)) ^ dilim_k) - GOV
kap_serit = ((KAPORTA - loft(KT, .65, 60, 56)) ^ dilim_k) - GOV
govde_tam = govde_tam - kap_oluk


def anten(s, z_taban, boy, veter, asagi=False):
    """ok gibi geriye yatik bicak anten, 0.96 kalin"""
    k = -1 if asagi else 1
    z0 = Z(z_taban) - k*.6
    return prism_xz([(X(s), z0), (X(s) - veter*.55, z0 + k*(boy + .6)), (X(s) - veter, z0 + k*(boy + .6)),
                     (X(s) - veter, z0)], -.48, .48)


# ------------------------------------------------------------ kanat koku ve kuyruk kirisleri
def kes(x_le, chord, y, t):
    return (X(x_le), chord*S, y, ZB, t*S)


KOK = kanat([kes(3.12, 1.66, Z(.20), .241), kes(3.35, 1.25, Z(.75), .241), kes(3.35, 1.25, YK, .241)])
KOK = yanlar(KOK)
kiris1 = loft([(3.45, .03, 1.15, 1.21, 1.27), (3.75, .135, 1.02, 1.26, 1.40), (6.6, .135, 1.02, 1.26, 1.40),
               (8.20, .135, 1.02, 1.26, 1.40), (8.40, .06, 1.07, 1.23, 1.33)], 0, 120, 48)
kiris1 = kiris1 ^ box([-999, -99, ZS], [999, 99, 99])
kiris1 = kiris1 - box([X(8.27), -9, ZT], [X(6.62), 9, 99])
KIRIS = yanlar(kiris1.translate([0, YB, 0]))
govde_tam = govde_tam + KOK + KIRIS
# katlanma yeri: V oluk ve menteseler
ust_yuz = ZB + Z(.241)
for k in (1, -1):
    govde_tam = govde_tam - prism_yz([(k*YK - .4, ust_yuz + .5), (k*YK + .4, ust_yuz + .5),
                                      (k*YK + .4, ust_yuz - .35), (k*YK, ust_yuz - .35)] if k > 0 else
                                     [(-YK + .4, ust_yuz + .5), (-YK - .4, ust_yuz + .5),
                                      (-YK - .4, ust_yuz - .35), (-YK, ust_yuz - .35)], X(4.65), X(3.30))
    govde_tam = govde_tam + cyl((X(3.80), k*(YK - .75), ust_yuz - .2), (X(3.45), k*(YK - .75), ust_yuz - .2), .6)
    z_ = ZB + Z(.241*.93) - .3                  # arka mentese
    govde_tam = govde_tam + cyl((X(4.25), k*(YK - .75), z_), (X(4.02), k*(YK - .75), z_), .6)

# ---------------- alt / ust ayrimi
ust = govde_tam ^ box([-999, -999, ZS], [999, 999, 999])
alt = govde_tam ^ box([-999, -999, -999], [999, 999, ZS])
# kanat kokunde ayrim yuzeyi ustunde kalan kama ucu en az 0.46
ust = ust + KOK.slice(ZS + .01).extrude(.46).translate([0, 0, ZS])
ust = ust + anten(1.75, 1.66, 2.0, 2.2) + anten(2.90, 1.69, 1.7, 2.0) + anten(3.35, 1.68, 1.4, 1.6)
alt = alt + anten(1.70, .84, 1.8, 2.0, True)
# burun alti iki kucuk algilayici
for s_, r_ in ((.18, .75), (.42, .65)):
    alt = alt + cyl((X(s_), 0, Z(.94)), (X(s_), 0, Z(.89) - .7), r_, r_*.7)
# kamera kuresi: silindir govde + yuvarlak alt
SK, RK = 2.55, Z(.23)
kam = hull(cyl((X(SK), 0, Z(.86)), (X(SK), 0, Z(.80)), RK*.86, seg=64), cyl((X(SK), 0, Z(.74)), (X(SK), 0, Z(.66)), RK, seg=64),
           ball((X(SK), 0, Z(.66)), RK, 64) ^ box([X(SK) - 9, -9, -9], [X(SK) + 9, 9, Z(.66)]))
kam = kam - box([X(SK) + RK - .45, -2.2, Z(.55)], [X(SK) + 9, 2.2, Z(.73)])      # on cam duzlugu
CAMLAR = ((-.7, 1.1), (1.2, .6))                # (y, yaricap): buyuk ve kucuk pencere
cam = lambda x0, x1: union([cyl((X(SK) + x0, y_, Z(.64)), (X(SK) + x1, y_, Z(.64)), r_) for y_, r_ in CAMLAR])
kam = kam - cam(RK - .75, RK + 1)
halka = cyl((X(SK), 0, Z(.775) - .2), (X(SK), 0, Z(.775) + .2), RK + 1) - cyl((X(SK), 0, 0), (X(SK), 0, 20), RK - .3, seg=64)
kam = kam - halka
alt = alt + kam

# ------------------------------------------------------------ dis kanat (katlanan kisim)
KS = [kes(3.35, 1.25, YK, .241), kes(3.45, 1.10, Z(3.0), .210), kes(3.60, .75, Z(7.0), .135)]


def veter_x(y, a):
    """y'de (mm) veterin a oranindaki x"""
    ys = [k[2] for k in KS]
    return np.interp(y, ys, [k[0] for k in KS]) - a*np.interp(y, ys, [k[1] for k in KS])


def kalin(y, a):
    u = [0, .02, .07, .15, .27, .38, .52, .68, .84, .95, 1.0]
    f = [.30, .50, .72, .89, .99, 1.0, .93, .74, .46, .22, .10]
    return float(np.interp(a, u, f)*np.interp(y, [k[2] for k in KS], [k[4] for k in KS]))


dis = kanat(KS)
# kanatcik ve flap ayrimlari, ust ve alt yuzde
def mentese(y0, y1, a=.74):
    pts = lambda p: cizgi(p, .42)
    c = pts([(veter_x(y0, a), y0), (veter_x(y1, a), y1)])
    for y in (y0, y1):
        c = c + pts([(veter_x(y, a), y), (veter_x(y, 1.05), y)])
    return c.extrude(60).translate([0, 0, -10])


hat = mentese(Z(1.55), Z(4.05)) + mentese(Z(4.20), Z(6.55))
dis = dis - ((dis - dis.translate([0, 0, -.22])) ^ hat)
dis = dis - ((dis - dis.translate([0, 0, .2])) ^ hat)
dis = dis - ((dis - dis.translate([0, 0, -.2])) ^ ust_cizgi([(3.70, 3.0), (3.90, 3.0)], .4))
# katlanma ucunda V oluk
dis = dis - prism_yz([(YK - .4, ust_yuz + .5), (YK + .4, ust_yuz + .5), (YK, ust_yuz - .35), (YK - .4, ust_yuz - .35)], -90, 0)


def alt_cikinti(y, s0, s1, derin, en):
    """kanat alti cikinti; kok tarafi 45 derece pahli (kanat dik basiliyor)"""
    yz = [(y - derin, ZB + .3), (y, ZB - derin), (y + en, ZB - derin), (y + en, ZB + .3)]
    yanp = [(X(s0), ZB + .3), (X(s0) - derin, ZB - derin), (X(s1) + derin, ZB - derin), (X(s1), ZB + .3)]
    return prism_yz(yz, -90, 0) ^ prism_xz(yanp, 0, 110)


for y in (1.95, 2.90, 3.85):                    # bos askilar
    dis = dis + alt_cikinti(Z(y), 3.55, 4.20, 1.5, .8)
for y in (1.65, 2.40, 3.40, 4.50, 5.40, 6.35):  # mentese kaportalari
    s_ = -veter_x(Z(y), .74)/S
    dis = dis + alt_cikinti(Z(y), s_ - .16, s_ + .14, .7, .5)
for y in (1.75, 2.60):                          # ust yuzde eyleyici kaportasi
    s_ = -veter_x(Z(y), .66)/S
    z_ = ZB + kalin(Z(y), .66) - .35
    dis = dis + hull(box([X(s_) - .3, Z(y), z_], [X(s_) + .3, Z(y) + .8, z_ + .8]),
                     box([X(s_) - 2.0, Z(y) + .6, z_], [X(s_) + 1.6, Z(y) + .8, z_ + .3]))
# kanat ucu: kamera yuvasi ve sonda
YU, ZU = Z(7.0), ZB + .8
uc = hull(ball((X(3.58), YU - 1.0, ZU), 1.0), ball((X(3.95), YU - 1.0, ZU), .8), ball((X(3.58), YU - 1.9, ZB + .5), .4))
uc = uc + hull(box([X(3.68), YU - 3.9, ZU - .45], [X(3.68) + .1, YU - .5, ZU + .45]),
               box([X(3.55), YU - 1.1, ZU - .45], [X(3.55) + 1.9, YU - .55, ZU + .45]))
dis = dis + (uc ^ box([-999, -999, ZB], [999, YU, 99]))
TAN = np.tan(np.radians(DIH))
dis = dis.transform([[1, 0, 0, 0], [0, 1, 0, 0], [0, TAN, 1, -YK*TAN]])
dis_sag = dis.mirror([0, 1, 0])

# ------------------------------------------------------------ ters V kuyruk
ZA = Z(2.50)
KAL = 1.5
egim = np.arctan2(YB, ZA - ZT)                  # bacagin dusey ile acisi
yari = KAL/2/np.cos(egim)                       # yatay yari kalinlik
tepe = ZA
dis_yz = [(YB + yari, ZT), (.9, tepe), (-.9, tepe), (-YB - yari, ZT), (-YB + yari, ZT)]
ic_z = ZT + (YB - yari)/np.tan(egim)
dis_yz += [(0, ic_z), (YB - yari, ZT)]
FIN_P = [(6.72, 1.345), (7.45, 2.60), (TE, 2.60), (TE, 1.345)]
kuyruk = prism_yz(dis_yz, X(TE) - .1, X(6.5)) ^ yan(FIN_P)


def yuz_dilim(k, ic, dis_):
    """k bacagin (+1 sol) orta duzleminden yatayda ic..dis_ mm arasi dilim"""
    f = lambda z, d: (k*(YB*(ZA - z)/(ZA - ZT) + d), z)
    return prism_yz([f(ZT - 3, ic), f(ZT - 3, dis_), f(ZA + 1, dis_), f(ZA + 1, ic)], X(9), X(6))


# dumen ayrimi (dis yuzde)
dumen_s = lambda z: 7.86 + (z - 1.43)*.09       # mentese hatti
hat = yan_cizgi([(dumen_s(1.43), 1.43), (dumen_s(2.44), 2.44)], .4)
for z_ in (1.76, 2.19):
    hat = hat + yan_cizgi([(dumen_s(z_), z_), (8.3, z_)], .4)
nokta = CrossSection()
for z_ in (1.60, 2.32):                         # mentese kulaklari
    nokta = nokta + CrossSection.circle(.42, 16).translate([X(dumen_s(z_) - .02), Z(z_)])
nokta = nokta.extrude(80).rotate([90, 0, 0]).translate([0, 40, 0])
hat = hat + nokta
# kuyruk numarasi: govdeye 0.3 oyuk (yuz 45 derece yatik, yatayda 0.43)
NO, NO_EN = yazi("PT-4", 2.2, .4)


def numara(k):
    cx = X(7.58)
    return (NO.mirror([1, 0]).translate([cx + NO_EN/2, Z(1.86)]) if k > 0 else NO.translate([cx - NO_EN/2, Z(1.86)]))


oyma = lambda k: numara(k).extrude(60).rotate([90, 0, 0]).translate([0, 30, 0]) ^ yuz_dilim(k, yari - .43, yari + 1)
for k in (1, -1):
    kuyruk = kuyruk - (hat ^ yuz_dilim(k, yari - .28, yari + 1)) - oyma(k)
    for z_ in (1.75, 2.15):                     # ic yuzde eyleyici kaportalari
        y_ = YB*(ZA - Z(z_))/(ZA - ZT) - yari + .1
        kuyruk = kuyruk + hull(ball((X(7.55), k*y_, Z(z_)), .2), ball((X(7.75), k*(y_ - .45), Z(z_)), .45),
                               ball((X(8.05), k*(y_ - .45), Z(z_)), .45), box([X(8.1), k*y_ - .2, Z(z_) - .2], [X(7.6), k*y_ + .2, Z(z_) + .2]))
    # kirisin icinden gecen dil: alta cikan ucu karin yuzgeci olur
    TB = [(7.50, 1.26), (7.50, 1.08), (7.64, .98), (TE, .98), (TE, 1.41), (7.62, 1.41)]
    # dilin kiris ortasindan asagisi on koselerden pahli: kuyruk on-arka ters ya da alttan bas asagi oturmaz
    plan = cs([(X(TE), -.6), (X(7.50) - 1.2, -.6), (X(7.50), -.15), (X(7.50), .15), (X(7.50) - 1.2, .6), (X(TE), .6)])
    plan = plan.translate([0, k*YB])
    duz = cs([(X(TE), -.6), (X(7.50), -.6), (X(7.50), .6), (X(TE), .6)]).translate([0, k*YB])
    ZK = Z(1.24)
    dil = plan.extrude(ZK + BOSLUK) + duz.extrude(99).translate([0, 0, ZK + BOSLUK])
    kuyruk = kuyruk + (yan(TB, k*YB - .6, k*YB + .6) ^ dil)
    ust = ust - plan.offset(BOSLUK, JoinType.Miter, 3.0).extrude(ZK)
    ust = ust - duz.offset(BOSLUK, JoinType.Miter, 3.0).extrude(ZT + .1 - ZK).translate([0, 0, ZK])
kuyruk = kuyruk ^ box([X(TE), -99, 0], [999, 99, 99])
kuyruk = kuyruk + box([X(TE), -.48, ZA - .3], [X(TE) + 2.0, .48, ZA + 1.3])     # tepe anteni

# ------------------------------------------------------------ pervane (3 palali, itici)
SP, ZP = 4.76, Z(1.50)
XP = X(SP)
gobek = union([cyl((XP, 0, ZP), (XP - 2.2, 0, ZP), 3.1, seg=64), cyl((XP - 2.2, 0, ZP), (XP - 4.0, 0, ZP), 3.1, 2.2, seg=64),
               cyl((XP - 4.0, 0, ZP), (XP - 5.4, 0, ZP), 2.2, 1.0, seg=64), cyl((XP - 5.4, 0, ZP), (XP - 6.0, 0, ZP), 1.0, .45, seg=32)])
RP = Z(1.00)
pala2 = [(-1.1, 1.5), (1.0, 1.5), (1.85, 4.6), (2.0, 8.5), (1.5, RP - 1.8), (.55, RP), (-.5, RP - .2),
         (-1.25, RP - 2.2), (-1.45, 8), (-1.25, 4.5)]
pala = prism_yz([(y, z + ZP) for y, z in pala2], XP - 1.5, XP)
# hucum kenari kalin, firar kenari ince
pala = pala.trim_by_plane(np.array([1.0, .26, 0])/np.hypot(1.0, .26), float((XP - .95)/np.hypot(1.0, .26)))
prop = gobek
for a in (0, 120, 240):
    prop = prop + turn(pala, (1, 0, 0), a, (0, 0, ZP))
prop = prop - (cyl((XP - 2.1, 0, ZP), (XP - 1.8, 0, ZP), 3.5) - cyl((XP - 3, 0, ZP), (XP, 0, ZP), 2.8))


# ------------------------------------------------------------ inis takimlari (yan gorunusu duz levha)
def cubuk(a, b, w):
    return cizgi([(X(a[0]), Z(a[1])), (X(b[0]), Z(b[1]))], w)


def levha(c, y, kalinlik):
    return c.extrude(kalinlik).rotate([90, 0, 0]).translate([0, y + kalinlik/2, 0])


def takim(c, s, zc, r, y):
    """bacak (yan gorunus) + tekerlek; jant olugu iki yuzde, bacak uzerinden de gecer"""
    m = levha(c + CrossSection.circle(r, 48).translate([X(s), zc]), y, TK)
    jant = (CrossSection.circle(r*.66, 40) - CrossSection.circle(r*.30, 32)).translate([X(s), zc])
    mil = CrossSection.circle(.3, 16).translate([X(s), zc])
    for yuz in (y - TK/2 + .2, y + TK/2 - .2):
        m = m - levha(jant + mil, yuz, .4)
    return m


TK = 1.7
RB, RA = Z(.17), Z(.22)         # burun ve ana teker yaricapi
ZTB, ZTA = Z(YER) + RB, Z(YER) + RA
# burun takimi: cift bacak, arkada makas, onde far
zb_ = YER + .17
c = (cubuk((1.10, .90), (1.14, zb_), 1.5) + cubuk((1.28, .90), (1.17, .46), .9)
     + cubuk((1.14, .58), (1.30, .46), .85) + cubuk((1.30, .46), (1.15, .34), .85)
     + cubuk((1.10, .66), (1.02, .66), 1.2) + cubuk((1.11, .46), (1.19, .46), 1.3))
c = c - CrossSection.square([60, 9]).translate([-60, Z(.832)])
burun = takim(c, 1.14, ZTB, RB, 0)


def ana(k):
    y = k*YB
    c = (cubuk((3.74, 1.09), (3.80, .55), 1.5) + cubuk((3.80, .55), (4.02, YER + .22), 1.5)
         + cubuk((3.42, 1.09), (3.79, .62), .95) + cubuk((3.81, .58), (4.06, .46), .85)
         + cubuk((4.06, .46), (3.96, .24), .85) + cubuk((3.62, .86), (3.92, 1.09), .85)
         + cubuk((3.74, .55), (3.87, .55), 1.5))
    c = c - CrossSection.square([60, 9]).translate([-90, ZB])
    return takim(c, 4.02, ZTA, RA, y)


# ------------------------------------------------------------ parcalar ve gecmeler
UST, ALT, KSOL, KSAG, KUY, PER, BUR, ASOL, ASAG, PIM, TAB = (
    "1_govde_ust", "2_govde_alt", "3_kanat_sol", "4_kanat_sag", "5_kuyruk", "6_pervane", "7_burun_takimi",
    "8_ana_takim_sol", "9_ana_takim_sag", "10_pimler_sonda", "11_stand_tabani")
P = {UST: ust, ALT: alt, KSOL: dis, KSAG: dis_sag, KUY: kuyruk, PER: prop, BUR: burun,
     ASOL: ana(1), ASAG: ana(-1), PIM: Manifold()}

G = []


def pahli(a, b, p=.45):
    return dikdortgen(a, b, p)


def ayna(poly):
    return [(-a, b) for a, b in poly][::-1]


def serbest_pim(ad, o, u, v, poly, derin, a, b):
    """iki parcada da yuva, arada ayri basilan pim"""
    u = np.array(u, float); v = np.array(v, float)
    G.append(Gecme(ad + " (1)", o, u, v, poly, derin, [PIM], [a], kok=0.0, uc=.35))
    G.append(Gecme(ad + " (2)", o, -u, -v, ayna(poly), derin, [PIM], [b], kok=0.0, uc=.35))


serbest_pim("on kama", (X(1.65), 0, ZS), (0, 0, 1), (1, 0, 0), pahli(2.0, 2.0, .7), 2.0, UST, ALT)
serbest_pim("arka kama", (X(2.95), 0, ZS), (0, 0, 1), (1, 0, 0), pahli(3.4, 2.0, .7), 2.0, UST, ALT)
serbest_pim("pervane mili", (XP, 0, ZP), (1, 0, 0), (0, 1, 0), pahli(1.7, 1.7, .6), 2.6, UST, PER)
# kanat pimleri: ayrim yuzeyine oturur. Solda genis pim onde dar arkada, sagda
# iki esit, birer kosesi kirik pim: kanat karsi tarafa girmez, sag kanat bas asagi da oturmaz.
# 1,25 mm kalinlik 0,6 cidara sigiyor.
for k, yad, part, pimler in ((1, "sol", KSOL, ((2.6, 6.2), (7.6, 9.8))), (-1, "sag", KSAG, ((2.6, 5.5), (6.9, 9.8)))):
    for n, (a0, a1) in enumerate(pimler):
        xc = X(3.35) - (a0 + a1)/2
        w = a1 - a0
        G.append(Gecme(f"kanat pimi {yad} {n + 1}", (xc, k*YK, ZS + .625), (0, k, 0), (1, 0, 0),
                       dikdortgen(w, 1.25, 0 if k > 0 else .9), 4.5, [UST], [part], pah=.2))
# burun takimi ve ana takimlar
G.append(Gecme("burun takimi", (X(1.14), -.1, Z(.842)), (0, 0, 1), (1, 0, 0), pahli(1.9, 1.5, 1.4), 2.9, [BUR], [ALT], kok=.7))
for k, yad, part in ((1, "sol", ASOL), (-1, "sag", ASAG)):
    G.append(Gecme(f"ana takim {yad}", (X(3.74), k*YB - .1, ZB), (0, 0, 1), (1, 0, 0), pahli(2.8, 1.5, 1.4), 2.15, [part], [ALT, UST], kok=.8))


# agirlik merkezi: dolu hacim uzerinden
def merkez(m):
    T = tris(m)
    v = np.einsum('ij,ij->i', T[:, 0], np.cross(T[:, 1], T[:, 2]))/6
    return (T.sum(1)/4*v[:, None]).sum(0), v.sum()


top = [merkez(m) for m in P.values() if not m.is_empty()]
CG = sum(a for a, _ in top)/sum(b for _, b in top)
# stand: uc tekerlek tabandaki sig yuvalara oturur
XT = float(np.clip(CG[0], X(4.15), X(3.25)))
ZEM = 0.6                       # yuva derinligi
ZT0 = Z(YER) + ZEM              # taban ust yuzu
P[TAB] = taban("BAYRAKTAR TB3", 92, 58, 8.0).translate([XT, 0, ZT0])
for s_, y_, r_ in ((1.14, 0, RB), (4.02, YB, RA), (4.02, -YB, RA)):
    h = float(np.sqrt(r_*r_ - (r_ - ZEM)**2)) + BOSLUK
    P[TAB] -= box([X(s_) - h, y_ - TK/2 - BOSLUK, Z(YER)], [X(s_) + h, y_ + TK/2 + BOSLUK, ZT0 + 5])

# pitot sondasi: burundaki yuvaya giren ayri cubuk
ZSN = Z(.9925)                  # burun ucunun ortasi
# pim 1,1 en x 1,5 boy, ust kosesi kirik: cubuk yalniz kanadi ustteyken girer; alt yuzler ayni (desteksiz).
# agiz pahsiz, burun ucunda dudak 0,5 kaliyor
SONDA = [(v + .27, -w) for v, w in pahli(1.5, 1.1, 1.0)][::-1]
g = Gecme("burun sondasi", (0, 0, ZSN), (-1, 0, 0), (0, 1, 0), SONDA, 3.0, [PIM], [ALT], kok=0.0, uc=.3, pah=0.0)
G.append(g)
P[PIM] = P[PIM] + prism_xz([(0, ZSN - .48), (8.0, ZSN - .48), (8.0, ZSN + .48), (0, ZSN + .48)], -.48, .48)
P[PIM] = P[PIM] + prism_xz([(4.6, ZSN), (5.8, ZSN), (5.2, ZSN + 1.8), (4.4, ZSN + 1.8)], -.48, .48)
gecmeleri_uygula(P, G)

# ------------------------------------------------------------ renkler
GRI, KOYU, KIRMIZI, BEYAZ, SIYAH, KGRI, METAL, TABAN = "gri", "koyu", "kirmizi", "beyaz", "siyah", "kamera", "gumus", "antrasit"
renkler = {GRI: (0.46, 0.49, 0.52), KOYU: (0.025, 0.028, 0.035), KIRMIZI: (0.55, 0.012, 0.012), BEYAZ: (0.85, 0.85, 0.85),
           SIYAH: (0.012, 0.012, 0.012), KGRI: (0.16, 0.18, 0.20), METAL: (0.62, 0.63, 0.65), TABAN: (0.06, 0.065, 0.075)}

# kanat hucum kenari siyah serit
def hucum(y0, y1, a=.11):
    ys = np.sort(np.append(np.linspace(y0, y1, 12), Z(3.0)))
    return prism_xy([(veter_x(y, -.2), y) for y in ys] + [(veter_x(y, a), y) for y in ys[::-1]], -5, 20)


serit = hucum(YK, YU - 3.0)
uc_cam = box([X(3.58) + .5, YU - 2.2, -9], [99, YU + 1, 20]) ^ box([-999, -999, ZU - 2], [999, 999, ZU + 4])
ky = -veter_x(Z(4.35), .5)/S


def kokart(s, y):
    d = lambda r: CrossSection.circle(r, 48).translate([X(s), y]).extrude(1.2).translate([0, 0, ZB - .9 + (abs(y) - YK)*TAN])
    return d(.55), d(1.2) - d(.55), d(1.9) - d(1.2)


i1, i2, i3 = kokart(ky, Z(4.35))
kanat_boya = lambda: [(GRI, None), (KIRMIZI, i1 + i3), (BEYAZ, i2), (KGRI, uc_cam), (KOYU, serit)]
ayna_y = lambda m: m.mirror([0, 1, 0])
# motor kaportasi kokardi
yk = lambda r: CrossSection.circle(r, 48).translate([X(4.22), Z(1.57)]).extrude(20).rotate([90, 0, 0]).translate([0, 20 + Z(.20), 0])
g1, g2, g3 = yk(.55), yk(1.1) - yk(.55), yk(1.7) - yk(1.1)
bant = union([box([X(s + .09), -30, 0], [X(s), 30, 40]) for s in (4.85, 5.75)])
bant = bant ^ (box([-999, YB - 4, 0], [999, YB + 4, 40]) + box([-999, -YB - 4, 0], [999, -YB + 4, 40]))
# kuyrukta bayrak, numara, siyah hucum kenari
on_serit = yan([(6.6, 1.345), (7.33, 2.60), (7.57, 2.60), (6.90, 1.345)])


# bomlarda pervane uyarisi (yalniz renk), iki kirmizi bandin arasi
def uyari(k):
    """k=+1 sol: disaridan bakinca yazi -X yonunde akar"""
    out = CrossSection()
    for metin, z_ in (("D\u0130KKAT PERVANE", 1.265), ("DANGER PROPELLER", 1.155)):
        c, en = yazi(metin, 1.0, .08)
        o = min(1.0, 10.6/en)
        c = c.scale([o, 1]).translate([-en*o/2, -.5])
        out = out + (c.mirror([1, 0]) if k > 0 else c).translate([X(5.30) - .6, Z(z_)])
    d = Z(.135)*.82     # yalniz dis yan yuz: kirisin alti ve ustu boyanmasin
    return out.extrude(5 - d).rotate([90, 0, 0]).translate([0, k*(YB + d) + (5 - d if k > 0 else 0), 0])


ikaz = uyari(1) + uyari(-1)


def fin_boya(k):
    """k=+1 sol: disaridan bakinca yazi -X yonunde akar"""
    dil = yuz_dilim(k, yari - .35, yari + .6)
    cx, cz = X(7.65), Z(2.22)
    w, h = 4.4, 2.9
    fl = CrossSection.square([w, h]).translate([cx - w/2, cz - h/2])
    # iki yanda da hilal buruna, yildiz kuyruga bakar
    ay = CrossSection.circle(.95, 40).translate([cx + .45, cz]) - CrossSection.circle(.76, 40).translate([cx + .20, cz])
    yz_ = [(cx - .85 + .5*(1 if i % 2 == 0 else .4)*np.cos(np.radians(36*i)),
            cz + .5*(1 if i % 2 == 0 else .4)*np.sin(np.radians(36*i))) for i in range(10)]
    ay = ay + cs(yz_)
    pr = lambda c: c.extrude(60).rotate([90, 0, 0]).translate([0, 30, 0]) ^ dil
    no = numara(k).offset(.06, JoinType.Miter).extrude(60).rotate([90, 0, 0]).translate([0, 30, 0])
    return pr(ay), pr(fl), (no ^ yuz_dilim(k, yari - .6, yari + .6)) + (nokta ^ dil)


fa, ff, fn = fin_boya(1)
sa, sf, sn = fin_boya(-1)
lens = cam(RK - 1.05, RK + 1)
lastik = lambda s, zc, r: levha(CrossSection.circle(r + .1, 48).translate([X(s), zc]) - CrossSection.circle(r*.55, 40).translate([X(s), zc]), 0, 9)
uclar = TUM - cyl((XP - 9, 0, ZP), (XP + 1, 0, ZP), RP - 2.4, seg=64)
uc_beyaz = uclar ^ (TUM - cyl((XP - 9, 0, ZP), (XP + 1, 0, ZP), RP - 1.4, seg=64))
boya = {
    UST: [(GRI, None), (SIYAH, agiz), (BEYAZ, g2), (KIRMIZI, g1 + g3 + ayna_y(g1 + g3) + bant + kap_serit + ikaz), (BEYAZ, ayna_y(g2))],
    ALT: [(GRI, None), (SIYAH, agiz + lens)],
    KSOL: kanat_boya(),
    KSAG: [(r, None if m is None else ayna_y(m)) for r, m in kanat_boya()],
    KUY: [(GRI, None), (BEYAZ, fa + sa), (KIRMIZI, ff + sf), (KOYU, fn + sn), (KOYU, on_serit)],
    PER: [(SIYAH, None), (BEYAZ, uc_beyaz), (METAL, cyl((XP - 9, 0, ZP), (XP + 1, 0, ZP), 3.15, seg=64))],
    BUR: [(METAL, None), (SIYAH, lastik(1.14, ZTB, RB))],
    ASOL: [(METAL, None), (SIYAH, lastik(4.02, ZTA, RA).translate([0, YB, 0]))],
    ASAG: [(METAL, None), (SIYAH, lastik(4.02, ZTA, RA).translate([0, -YB, 0]))],
    PIM: [(METAL, None)],
    TAB: [(TABAN, None), (BEYAZ, box([XT - 60, -40, ZT0 - 7.9], [XT + 60, -29.02, ZT0 - .4]))],
}
# yuva icleri govde renginde kalsin
for g_ in G:
    ic = xf(hull(g_._dilim(-g_.kok - .5, BOSLUK + .35), g_._dilim(g_.derin + .6, BOSLUK + .35)), g_._M())
    for k_ in g_.soket:
        boya[k_].insert(1, (boya[k_][0][0], ic))

# ------------------------------------------------------------ baski yonleri (montaj -> tabla)
Rx, Ry = (lambda a: rot((1, 0, 0), a)), (lambda a: rot((0, 1, 0), a))
orient = {UST: I, ALT: Rx(180), KSOL: Rx(90), KSAG: Rx(-90), KUY: Ry(-90), PER: Ry(90), BUR: Rx(90),
          ASOL: Rx(90), ASAG: Rx(90),
          PIM: [I, Ry(90), Ry(90), Rx(90)],      # x sirasiyla: mil, arka kama, on kama, sonda
          TAB: I}
sira = [ALT, PIM, UST, PER, KUY, KSOL, KSAG, BUR, ASOL, ASAG, TAB]
ix = {g.ad: i for i, g in enumerate(G)}
kesitler = [("on kama", ix["on kama (1)"], (0, 1, 0)), ("arka kama", ix["arka kama (1)"], (0, 1, 0)),
            ("kanat pimi", ix["kanat pimi sol 1"], (1, 0, 0)), ("pervane mili", ix["pervane mili (1)"], (0, 1, 0)),
            ("burun takımı", ix["burun takimi"], (0, 1, 0)), ("ana takım", ix["ana takim sol"], (0, 1, 0)),
            ("sonda", ix["burun sondasi"], (0, 0, 1))]
patlat = {UST: [0, 0, 22], ALT: [0, 0, -4], KSOL: [0, 42, 22], KSAG: [0, -42, 22], KUY: [-12, 0, 52], PER: [-18, 0, 30],
          BUR: [6, 0, -24], ASOL: [0, 20, -20], ASAG: [0, -20, -20], PIM: [0, 0, 9], TAB: [0, 0, -44]}

if __name__ == "__main__":
    kok = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))
    print(f"agirlik merkezi s={-CG[0]/S:.2f} m (burun tekeri 1.14, ana teker 4.02)")
    aktar(kok, dict(model="tb3", parts=P, orient=orient, boyalar=boya, renkler=renkler, gecmeler=G, sira=sira,
                    ters=[], kesitler=kesitler, patlat=patlat,
                    gorunum=dict(ad="tb3", merkez=[-58.0, 0.0, 12.0], boy=190.0, egim=0,
                                 stand=[TAB], dosya="0_tb3_tamami")))

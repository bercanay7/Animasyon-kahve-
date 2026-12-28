"""Büyük kuş: otuz karoluk (5x6) tek resim. Yerel eksen 1200x1440, sağa bakar; gözü 5. sütun 2. sıradaki karonun ortası."""
from ortak import *
EN, BOY = 1200., 1440.; GZ = (1080., 360.); ALT = (226, 176, 84); ISK = (255, 240, 205)
def gen(P): return np.asarray(P, float)
def telek(c, x, y, a, L, w, col, uc=None, ic=AK, tah=5., eg=.10):                         # geniş telek: orta damar, uçta ikinci renk
    n = 26; u = np.linspace(0, 1, n); X = L*u; Y = eg*L*u*u; k = w*np.sin(np.pi*np.minimum(1, u*.93+.07))**.55*(.55+.45*u); k[-1] = 0; U = np.stack([X, Y-k], 1); V = np.stack([X, Y+k], 1); c.save(); c.translate(x, y); c.rotate(math.degrees(a)); p = yol([(0, 0)]+[tuple(q) for q in U[1:]]+[tuple(q) for q in V[::-1][1:-1]], True); c.drawPath(p, dolgu(col)); c.save(); c.clipPath(p, True)
    if uc is not None: c.drawPath(yol([(L*.74, -w*2+eg*L*.5), (L*.82, eg*L*.62), (L*.74, w*2+eg*L*.6), (L*1.2, w*3+eg*L), (L*1.2, -w*3)], True), dolgu(uc)); c.drawPath(yol([(L*.74, -w*2+eg*L*.5), (L*.82, eg*L*.62), (L*.74, w*2+eg*L*.6)]), kalem(AK, 5))
    for i in range(3, n-3, 2): [c.drawLine(X[i]-w*.1, Y[i], X[i]+w*.55, Y[i]+z*k[i], kalem(ic, 2.4, .45)) for z in (-1, 1)]
    c.restore(); c.drawPath(yol(list(zip(X[:-2], Y[:-2]))), kalem(ic, 4.2)); c.drawPath(p, kalem(TAH, tah)); c.restore()
def pullar(c, p, x0, y0, x1, y1, r, C, a=1.):                                             # gövde pulları
    c.save(); c.clipPath(p, True); j = 0; y = y1
    while y > y0-r:
        x = x0-r+(r if j % 2 else 0)
        while x < x1+r: q = skia.Rect.MakeLTRB(x-r, y-r, x+r, y+r); c.drawOval(q, dolgu(C[(j+int(x/r)) % len(C)], a)); c.drawArc(q, 0, 180, False, kalem(AK, 4, .75*a)); c.drawCircle(x, y+r*.35, r*.17, dolgu(AK, .8*a)); x += 2*r
        y -= r*.86; j += 1
    c.restore()
KUY = [(290, 1010, 2.78, .84, MER, KOB, ALT), (310, 1035, 2.40, 1.10, ZUM, KOB, MER), (345, 1060, 2.02, 1.02, TUR, KOB, MER), (395, 1085, 1.62, .92, KOB, SOL, MER), (455, 1095, 1.24, .98, MER, KOB, ALT), (520, 1090, .90, 1.24, ZUM, KOB, MER), (600, 1070, .54, 1.62, TUR, KOB, ALT)]
TAC = [(985, 300, 3.02, .52, KOB, SOL, MER), (990, 270, -2.86, .64, MER, KOB, ALT), (1008, 248, -2.46, .72, TUR, KOB, MER), (1034, 232, -2.08, .66, ZUM, KOB, ALT), (1064, 224, -1.72, .50, MER, KOB, ALT)]
GOV = [(1082, 222), (1020, 236), (968, 290), (952, 372), (958, 460), (930, 545), (850, 625), (720, 690), (570, 770), (420, 868), (310, 968), (300, 1060), (400, 1118), (560, 1120), (720, 1062), (860, 965), (965, 850), (1034, 725), (1066, 610), (1100, 530), (1146, 462), (1166, 372), (1146, 276)]
def buyuk(c, t=0., kn=0., ruh=1.):                                                       # kn: kanat kıpırtısı; göz ayrı çizilir
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, EN, BOY)); s = math.sin(t*1.1)
    for i, (x, y, r, k) in enumerate(((90, 1180, 90, 1), (1080, 900, 120, -1), (1090, 90, 78, 1), (620, 100, 92, -1), (110, 90, 84, 1), (820, 1330, 80, 1), (1090, 1180, 86, -1))): helezon(c, x, y, r, k, SOL, .42, 3.2, i)
    for i, (x, y, a, L, an, ic, gz) in enumerate(KUY): tuy(c, x, y, a+.025*math.sin(t*.9+i*.7), L, 1., 1., 0., an, ic, gz, tah=5.)
    for i, (x, y, a, L, an, ic, gz) in enumerate(TAC): tuy(c, x, y, a+.03*math.sin(t*1.3+i), L, 1., 1., 0., an, ic, gz, tah=4.)
    p = yol(GOV, True); c.drawPath(p, dolgu(TUR)); pullar(c, p, 260, 470, 1160, 1160, 44, (TUR, kar(TUR, KOB, .35), kar(TUR, ZUM, .5))); c.save(); c.clipPath(p, True)
    gs = yol([(1160, 455), (1070, 520), (1010, 650), (930, 800), (790, 930), (620, 1030), (420, 1085), (420, 1180), (800, 1180), (1180, 800)], True); c.drawPath(gs, dolgu(ALT)); c.drawPath(gs, kalem(TAH, 5)); [c.drawArc(skia.Rect.MakeXYWH(X_-46, Y_-30, 92, 64), 10, 150, False, kalem(MER, 8)) for X_, Y_ in ((1076, 590), (1052, 672), (1014, 752), (962, 828), (896, 896), (816, 954), (726, 1004), (628, 1044), (524, 1074))]
    ya = yol([(940, 470), (1010, 478), (1080, 462), (1160, 420), (1160, 500), (1080, 560), (1000, 570), (920, 540)], True); c.drawPath(ya, dolgu(MER)); c.drawPath(ya, kalem(TAH, 5)); [c.drawCircle(X_, Y_, 9, dolgu(AK)) for X_, Y_ in ((966, 508), (1012, 522), (1060, 512), (1104, 486))]; c.restore(); c.drawPath(p, kalem(TAH, 7))
    gg = yol([(1138, 306), (1168, 316), (1192, 366), (1192, 446), (1174, 412), (1150, 402), (1134, 404)], True); c.drawPath(gg, dolgu(ALT)); c.drawPath(gg, kalem(TAH, 6)); c.drawPath(yol([(1142, 372), (1162, 370), (1180, 384)]), kalem(TAH, 4)); c.drawCircle(1160, 342, 4, dolgu(TAH))
    ox, oy = 700, 775.; e = .035*s+kn                                                     # kanat: üç kat telek, yukarı sola açılır
    for i in range(10): u = i/9; telek(c, ox-30*u, oy+10*u, D_(186+u*82)+e*(1-.4*u), 770-190*abs(u-.40), 60, (KOB, LAC)[i % 2], MER, SOL, 5., -.12)
    for i in range(9): u = i/8; telek(c, ox-10*u, oy, D_(190+u*84)+e*.8, 520-60*abs(u-.4), 54, (TUR, ZUM)[i % 2], ALT, AK, 5., -.10)
    for i in range(8): u = i/7; telek(c, ox, oy, D_(194+u*92)+e*.6, 300, 46, (MER, kar(MER, TAH, .22))[i % 2], AK, AK, 5., -.08)
    om = yol([(ox-70, oy-86), (ox+30, oy-104), (ox+112, oy-50), (ox+122, oy+40), (ox+40, oy+108), (ox-70, oy+90), (ox-112, oy+6)], True); c.drawPath(om, dolgu(KOB)); pullar(c, om, ox-130, oy-120, ox+130, oy+120, 34, (KOB, TUR)); c.drawPath(om, kalem(TAH, 6)); c.restore()
def goz(c, u, t=0.):                                                                     # büyük kuşun gözü: badem, u 0 kapalı 1 açık (içindeki küçük kuş ayrı)
    if u <= .02: c.drawPath(yol([(GZ[0]-84, GZ[1]+6), (GZ[0], GZ[1]+22), (GZ[0]+66, GZ[1]+2)]), kalem(TAH, 7)); return
    h = 78*u; p = yol([(GZ[0]-100, GZ[1]+10), (GZ[0]-50, GZ[1]-h*.72), (GZ[0]+20, GZ[1]-h*.92), (GZ[0]+72, GZ[1]-h*.30), (GZ[0]+88, GZ[1]+8), (GZ[0]+30, GZ[1]+h*.80), (GZ[0]-48, GZ[1]+h*.76)], True); c.drawPath(p, dolgu(ISK)); c.drawPath(p, kalem(TAH, 9)); c.drawPath(yol([(GZ[0]-112, GZ[1]+8), (GZ[0]-52, GZ[1]-h*.92-8), (GZ[0]+24, GZ[1]-h*1.08-10), (GZ[0]+92, GZ[1]-h*.35)]), kalem(MER, 9))
def D_(a): return math.radians(a)

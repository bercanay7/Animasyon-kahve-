"""G: ayna. H: en başa dönüş ve yarım cümle"""
from s_e import *
import s_a
from sehir import _rs
from su import taban
from s_b2 import kart
def isikli(k, t):
    """derinde arayan ışık; bulduğu şey bir kâğıttır"""
    S = k.S; a, b = Z['G01']; tr = kel('G01', 'Tarihçilerin'); yk = kel('G01', 'yoktu'); pl = kel('G01', 'Platon'); c = k.c; c.drawPaint(boya('kumlu', ('lacivert', 'civit', 'mavi', 'kalay', 'civit'), 2.2, 0, 0, 0)); [c.drawPath(serit([(x, y+(16+4*i)*math.sin(x*.006+i*1.7+t*.12)) for x in range(-60, 2000, 90)], (2, 7, 2, 7, 2), 60), duz(('mavi', 'lacivert', 'acik')[i % 3], .6)) for i, y in enumerate(range(70, 1080, 112))]; r = _rs(4)
    for i in range(6): x = (r.uniform(0, 2200)+t*(26+9*i)*(1 if i % 2 else -1)) % 2300-190; y = r.uniform(120, 960)+20*math.sin(t+i); f = 1 if i % 2 else -1; koy(c, yol([(x+44*f, y), (x+8*f, y-16), (x-26*f, y-3), (x-48*f, y-16, 1), (x-42*f, y), (x-48*f, y+16, 1), (x-26*f, y+3), (x+8*f, y+16)]), duz('mavi'), [('acik', 3)], ('civit', 1))
    A = k.al(); u = ara(t, pl-.5, b+.7); m = Kat(S); c = m.c; kagit_zemin(c, S); plan(c, 960, 560, 1.75, 1., 'civit', True, 7., t); B = m.al(); v = (t-a+1.2)/(pl-a+.8); v = max(0, min(1, v)); X = 300+1330*(.5-.5*math.cos(v*2.55*math.pi)); X = X*(1-u)+960*u; Y = 560+230*math.sin(v*4.4)*(1-u); x, y = _izgara_(m, S); R1 = 330+40*math.sin(t*1.1)+1500*u**2.2; d = np.hypot(x-X, (y-Y)*1.05); L_ = np.clip((R1-d)/120+.5, 0, 1); L_ = L_*L_*(3-2*L_)
    ort = 1-np.clip(np.hypot((x-960)/760, (y-560)/440), 0, 1.6)*.55; ku = np.array((*rgb('gece'), 255), f32); A1 = A.astype(f32)*(.50+.06*np.sin(x*.004+t*.5)[..., None]+.95*L_[..., None])+np.array((*rgb('isik'), 0), f32)*(.16*L_*(1-.6*u))[..., None]+ku*(.22*(1-L_))[..., None]; g = np.clip(1.25*u*1.0+.0, 0, 1)*L_; O = A1*(1-g[..., None])+B.astype(f32)*g[..., None]; return np.clip(O[..., :3], 0, 255).astype(np.uint8)
def _izgara_(m, S): h = Harita(S); return h.x, h.y
KIM['platonc'] = dict(KIM['cocuk'], bez=('bal', 'kum', 'krem', 'kiremit', 'bal'), kenar='asi', sac=('kum', 'toprak', 'bal', 'krem', 'kum'))
def liman_b(k, t):
    """çocuk Platon'un baktığı liman: çizim aynı, renkler başka"""
    c = k.c; a, b = Z['G02']; ln = kel('G02', 'Limanı'); yz = kel('G02', 'Yüzden'); g = ara(t, ln-.4, ln+3); z = 1.0+.10*g; c.save(); c.translate(1060, 420); c.scale(z, z); c.translate(-1060, -420); liman(c, t, PAL_B, a, .0+.0*t); q0 = ara(t, yz-.3, yz+.3)
    if q0 > 0:                                                                                                                           # haraç: her renkten sandıklar limana akar, altın yığılır
        for i in range(26):
            u = ((t-yz+.9)*.40-i*.030); 
            if not 0 < u < 1: continue
            s_ = _rs(i); x0 = (-80, 2000)[i % 2]; y0 = s_.uniform(560, 1000); x1, y1 = 960+s_.uniform(-150, 150), 510; e = yumusak(u); x = x0+(x1-x0)*e; y = y0+(y1-y0)*e-90*math.sin(e*math.pi); y = y0+(y1-y0)*e-26*math.sin(e*math.pi)+3*math.sin(t*2.4+i); kk = 2.3-1.2*e; c.drawPath(serit([(x-52*kk, y+20*kk), (x, y+25*kk), (x+52*kk, y+20*kk)], (.4, 3*kk, .4), 14), duz('krem', .8)); koy(c, yol([(x-46*kk, y+6*kk, 1), (x-30*kk, y+11*kk), (x+30*kk, y+11*kk), (x+46*kk, y+6*kk, 1), (x+30*kk, y+24*kk), (x-30*kk, y+24*kk)]), duz('toprak'), [('bal', 3)], ('is_', 1.4)); koy(c, yol([(x-22*kk, y-12*kk, 1), (x-15*kk, y-24*kk), (x-4*kk, y-21*kk), (x+5*kk, y-28*kk), (x+15*kk, y-22*kk), (x+22*kk, y-12*kk, 1)]), boya('kumlu', ALTIN, .3), [('isik', 3)], ('tunc', 1.2)); koy(c, yol([(x-26*kk, y-14*kk, 1), (x+26*kk, y-14*kk, 1), (x+21*kk, y+14*kk, 1), (x-21*kk, y+14*kk, 1)]), duz(('nar', 'yesim', 'mor', 'zeytin', 'mercan', 'turkuaz')[i % 6]), [('altin', 4)], ('is_', 1.6)); ince(c, [(x-24*kk, y-1*kk), (x, y+1*kk), (x+23*kk, y-1*kk)], 'isik', (1, 2.4, 1))
        h = ara(t, yz+.7, yz+2.4); h > 0 and koy(c, yol([(960-190*h, 512, 1), (960-90*h, 512-52*h), (960, 512-96*h), (960+90*h, 512-52*h), (960+190*h, 512, 1)]), boya('kumlu', ALTIN, .5), [('isik', 5), ('altin', 3)], ('tunc', 2))
    c.restore(); ck = ara(t, yz-.6, yz+.8); yarim(c, 'platonc', 330-620*ck, 500+90*ck, 2.5, True, t, 1, egik=3+2*math.sin(t*.7), kas=.8, goz_=1.12, bak=.15)
def heykel(k, t):
    """altın ve fildişi: yalnız eteği ve ayağı; insanlar ucuna yetişmez"""
    c = k.c; a = kel('G02', 'Tapınağında'); b = Z['G02'][1]; u = ara(t, a-.8, b+1.4); z = 1.02; c.drawPaint(boya('kumas', ('asi', 'gulbahar', 'kiremit', 'asi', 'toprak'), 1.8, 90)); cam = 250*u; c.save(); c.translate(0, cam); sutunlar(c, (90, 400, 1520, 1830), -260, 960, 150, ('krem', 'beyaz', 'kum', 'krem', 'beyaz'), 'kum'); koy(c, yol([(-40, 955), (960, 940), (1960, 955), (1960, 1230, 1), (-40, 1230, 1)]), boya('tas', ('krem', 'kum', 'turkuaz', 'krem', 'kum'), .9), [('beyaz', 5), ('kum', 2)]); isik_hale(c, 960, 300, 900, 'zirnik', .55)
    koy(c, dik(560, 880, 800, 80, 4), boya('kumlu', ('krem', 'beyaz', 'kum', 'krem', 'gumus'), .7), [('altin', 6)], ('tunc', 2)); P = yol([(700, -500, 1), (672, 100), (640, 560), (610, 830, 1), (690, 806), (770, 832), (850, 806), (930, 834), (1010, 806), (1090, 832), (1170, 806), (1240, 832), (1310, 824, 1), (1286, 560), (1250, 100), (1220, -500, 1)]); koy(c, P, boya('kumlu', ALTIN, 1.1, 90), [('isik', 10), ('altin', 5)], ('tunc', 3)); c.save(); c.clipPath(P, True); [ince(c, [(740+i*46, -500), (724+i*50, 200), (650+i*62+10*math.sin(i*2), 870)], ('tunc', 'isik', 'toprak')[i % 3], (3, 10, 8)) for i in range(11)]; [ciz(c, cizgi([(600, 770-j*30), (960, 786-j*30), (1330, 770-j*30)]), ('turkuaz', 'isik')[j], 9) for j in range(2)]; c.restore()
    U_ = yol([(712, -500, 1), (690, 60), (668, 232, 1), (740, 292), (800, 226, 1), (880, 300), (960, 232, 1), (1040, 300), (1120, 226, 1), (1186, 292), (1256, 232, 1), (1232, 60), (1208, -500, 1)]); koy(c, U_, boya('kumlu', ALTIN, 1.1, 80), [('isik', 10), ('altin', 5)], ('tunc', 3)); c.save(); c.clipPath(U_, True); [ince(c, [(760+i*44, -500), (752+i*46, 0), (716+i*54, 290)], ('tunc', 'isik', 'toprak')[i % 3], (3, 9, 6)) for i in range(10)]; c.restore(); c.drawPath(serit([(694, 40), (960, 74), (1228, 40)], (20, 24, 20), 20), duz('nar')); c.drawPath(serit([(694, 40), (960, 74), (1228, 40)], (5, 6, 5), 20), duz('isik'))     # belden bağlı üst kumaş: perde değil giysi
    for x, f in ((820, 1), (1100, -1)):                                                                                                # fildişi ayak: beş parmak, altın kayışlı sandal
        koy(c, dik(x-92, 884, 184, 18, 8), duz('tunc'), [('altin', 5)], ('toprak', 1.5)); koy(c, yol([(x-52, 812), (x-66, 852), (x-76, 884, 1), (x+76, 884, 1), (x+66, 852), (x+52, 812)]), boya('hafif', ('krem', 'beyaz', 'krem', 'kum', 'krem'), .4), [('beyaz', 4)], ('toprak', 1.6))
        for i in range(5): X = x+f*(50-i*27.); q = (21, 16, 15, 14, 12)[i]; koy(c, daire(X, 878, q*.86, q), duz('krem'), [('beyaz', 3)], ('toprak', 1.6)); koy(c, daire(X, 884, q*.44, q*.36), duz('beyaz'), (), ('kum', 1.2))
        c.drawPath(serit([(x-74, 846), (x, 828), (x+74, 846)], (9, 11, 9), 16), duz('altin')); c.drawPath(serit([(x+f*36, 868), (x+f*14, 838), (x, 800)], (6, 8, 8), 14), duz('altin'))
    kalkan(c, 1440, 700, 206, 3); [insan(c, x, 1010+dy, 3.4, q, t, i, 0, i % 2 > 0, sac=('toprak', 'is_', 'kum')[i % 3]) for i, (x, dy, q) in enumerate(((330, 0, 'krem'), (450, 26, 'turkuaz'), (640, 6, 'nar'), (1330, 24, 'kum'), (1600, 0, 'krem'), (1720, 30, 'mor')))]; c.restore(); isik_hale(c, 960, 0, 620*u+80, 'isik', .75*u)
def donanma(k, t):
    """batıya giden tarak: bütün dişler gider, bir yelken döner"""
    c = k.c; a, b = Z['G03']; gk = kel('G03', 'Gidenlerin'); kc = ara(t, gk-1.2, gk+1.); c.drawPaint(boya('dalga', DENIZ, 1.15, 0, t*20)); c.saveLayerAlpha(None, int(255*.85*kc)); c.drawPaint(boya('dalga', AKSAM, 1.15, 0, t*20)); c.restore(); on = 1500-3150*ara(t, a-1.6, gk+1.1)
    for j in range(7):
        for i in range(9):
            y = 70+i*120+(60 if j % 2 else 0); x = on+j*190+26*math.sin(i*1.9+j)+(abs(i-4)*34)
            if x < -160 or x > 2100: continue
            [c.drawPath(serit([(x+60, y+4+q*10), (x+150, y+6+q*18), (x+250+20*math.sin(t*2+i), y+4+q*26)], (2.5, 1.6, .3), 14), duz('krem', .7)) for q in (-1, 1)]; gemi(c, x, y, 1.75, PAL_B['yel'][(i+j) % 5], PAL_B['gov'][(i+j) % 3], PAL_B['ser'][(i*2+j) % 5], t*1.4, i*3+j, True, True)
    r = _rs(6); q = ara(t, gk-.5, gk+2.)
    for i in range(16): x, y = r.uniform(120, 1300), r.uniform(120, 960); x += 40*math.sin(t*.3+i); y += 12*math.sin(t*.8+i); u = max(0, min(1, q*2-r.random())); u > 0 and (c.save(), c.translate(x, y), c.rotate(r.uniform(-40, 40)+8*math.sin(t+i)), c.drawPath(dik(-34*u, -4, 68*u, 8, 3), duz(('toprak', 'is_', 'asi')[i % 3])), c.drawPath(serit([(-44*u, 9), (0, 12), (44*u, 9)], (.4, 2.4, .4), 10), duz('krem', .6)), c.restore())
    v = max(0, t-gk+.5); x = -120+v*215; y = 560+16*math.sin(t*1.3); v > 0 and (gemi(c, x, y, 2.3, 'beyaz', 'civit', 'turkuaz', t*.6, 2, False, False, a=5*math.sin(t*1.1)), [c.drawPath(serit([(x-80, y+4+q_*10), (x-190, y+6+q_*18), (x-300, y+4+q_*24)], (2.5, 1.6, .3), 14), duz('krem', .6)) for q_ in (-1, 1)])
def _yk(t): return ara(t, Z['G04'][0]-.6, Z['G04'][1]+1.6)
def ayna_iki(k, t):
    """iki şehir üst üste gelir, kilitlenir: aynı şehir"""
    S = k.S; a4 = Z['G04'][0]; a5, b5 = Z['G05']; ay = kel('G05', 'Aynı'); at_ = kel('G05', 'Atlantis,'); es = kel('G05', 'Eski'); u = .30*ara(t, a4-1, Z['G04'][1]+1.4)+.70*ara(t, ay-.5, ay+1.5); dx = 460*(1-u); z = 1.0+.16*ara(t, ay-.6, b5+1.5); h = lambda x: (960+(x-960)*z)
    m = Kat(S); c = m.c; c.save(); c.translate(960, 540); c.scale(z, z); c.save(); c.translate(-dx, -20+6*math.sin(t*.5)*(1-u)); c.scale(1.02, 1.02); sade(c, t); c.restore(); c.restore(); E1 = m.al(); m = Kat(S); c = m.c; c.save(); c.translate(960, 540); c.scale(z, z); c.save(); c.translate(dx, -20-6*math.sin(t*.5)*(1-u)); c.scale(1.02, 1.02); halkali(c, t); c.restore(); c.restore(); E2 = m.al()
    x, y = _izgara_(m, S); kay = -330*ara(t, at_-.4, at_+.9)*(1-ara(t, es-.5, es+.8))+330*ara(t, es-.5, es+.8)*(1-ara(t, b5+.1, b5+1.3)); e = 960+kay*z+(.20*(y-540)+30*(np.abs((y/46.) % 2-1)*2-1))*u;                    # taranmış, eğik, dişli sınır: tek kıvrım yan yüz okunuyordu
    M = np.clip((x-e)/2.5+.5, 0, 1).astype(f32); kor = np.clip((x-960)*0+1, 0, 1)
    M1 = 1-M*(E2[..., 3]/255.).astype(f32); A = np.zeros_like(E1); Q = ustune(A, E1, M1.astype(f32)); Mx = np.where(E1[..., 3] > 0, M, 1).astype(f32); Q = ustune(Q, E2, Mx); d = (np.exp(-((x-e)/5)**2)*(E1[..., 3]/255.)*(E2[..., 3]/255.))[..., None]; Q = np.clip(Q*(1-d)+np.array((*rgb('krem'), 255), f32)*d, 0, 255).astype(np.uint8)
    return taban(Q, S, ('su', 'kum', .35), .42)
def tepe_yan(c, t, p, saray_=0.):
    """kıyıdaki tepe şehri; p: renkler. saray_: yansımadaki fazlalık"""
    koy(c, yol([(-620, 10, 1), (-560, -60), (-430, -110), (-300, -190), (-130, -270), (60, -290), (250, -230), (400, -130), (560, -60), (620, 10, 1)]), boya(p['ds'], p['yr'], .9, 0, 0, 0), [('krem', 8), (p['yr'][1], 4)], ('toprak', 1.8)); E = [(-470, -76), (-390, -104), (-300, -150), (-215, -190), (-330, -88), (-240, -112), (-140, -140), (-40, -120), (70, -130), (170, -140), (260, -120), (350, -92), (450, -64), (300, -180), (-120, -226), (190, -206), (-30, -190), (90, -200)]
    for i, (x, y) in enumerate(sorted(E, key=lambda q: q[1])): (saray(c, x, y, .95, 3, 'krem', 'gulbahar') if saray_ and i % 3 == 0 else ev(c, x, y, 2.0, p['ct'][i % len(p['ct'])], p['dv'], i % 2 > 0))
    [zeytin(c, x, y, 1.9, s=x) if not saray_ else servi(c, x, y, 1.9) for x, y in ((-520, -36), (-180, -70), (20, -60), (230, -56), (500, -34), (-380, -40))]; tapinak(c, 20, -276, 2.0, p['tp'], p['al']); saray_ and [saray(c, x, -262, 1.3, 4, 'beyaz', 'nar') for x in (-130, 170)]
YER = dict(ds='iri', yr=('fistik', 'kum', 'zeytin', 'bal', 'kiremit'), ct=('kiremit', 'asi'), dv='krem', tp='krem', al='kiremit'); ALT = dict(ds='kumlu', yr=('altin', 'zirnik', 'bal', 'isik', 'isik'), ct=('nar', 'gulbahar', 'turkuaz'), dv='beyaz', tp='gumus', al='altin')
def ayna(k, t):
    """yukarıda toprak şehir, suda altın yansıması; kayıklar yansımanın içinde arar"""
    S = k.S; a, b = Z['G06']; bz = kel('G06', 'Biz'); hl = kel('G06', 'hâlâ'); g = ara(t, bz-.8, hl+.6); z = 1.06+.44*g; cy = 470+230*g; y0 = 470; c = k.c; gokyuzu(c, t, ('krem', 'gul', 'acik', 'gumus', 'beyaz'), 1.8); isik_hale(c, 1500, 160, 520, 'isik', .6); c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -cy); c.save(); c.translate(960, y0); tepe_yan(c, t, YER); c.restore(); c.restore(); A = k.al()
    m = Kat(S); c = m.c; c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -cy); c.drawPaint(boya('dalga', DENIZ, 1.2, 0, t*14)); isik_hale(c, 960, y0+240, 560, 'zirnik', .55+.3*g); c.save(); c.translate(960, y0); c.scale(1.04, -1.42); tepe_yan(c, t, ALT, 1.); c.restore(); c.restore(); B = m.al(); hm = Harita(S); s_ = 540+(y0-cy)*z; x, y = hm.x, hm.y; d = np.clip((y-s_)/300, 0, 1.4); hm.x = (hm.x+(4+8*d)*np.sin(y*.060/z*1.4-t*1.9+1.4*np.sin(x*.006+t*.4))*(1-.35*g)).astype(f32); hm.y = (hm.y+5*np.sin(x*.012+t*1.1)).astype(f32); B = hm.bas(B); e = s_+5*np.sin(x*.011+t*1.2)+3*np.sin(x*.027-t*1.7); O = karistir(A, B, np.clip((y-e)/2.5+.5, 0, 1).astype(f32))
    m = Kat(S); c = m.c; c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -cy); c.drawPath(serit([(x_, y0+4*math.sin(x_*.011+t*1.2)) for x_ in range(-60, 2000, 60)], (3, 4, 3), 60), duz('krem', .9)); [c.drawPath(serit([(960+q-w, y), (960+q, y+3*math.sin(t+i)), (960+q+w, y)], (.3, 3.4, .3), 16), duz('krem', .55)) for i, (q, y, w) in enumerate(((-320, 540, 130), (260, 590, 170), (-90, 660, 210), (380, 730, 150), (-420, 760, 140), (60, 820, 190)))]
    for i, (x0, yy, kk, v) in enumerate(((560, 600, 1.5, 15), (1330, 650, 1.7, -13), (900, 745, 2.1, 9), (1500, 800, 2.2, -11), (420, 780, 2.0, 12), (1130, 560, 1.2, -9))):                            # arayan kayıklar: fener ve ip
        q = cik(adim(t, bz+.2+i*.32, bz+1.0+i*.32))
        if q <= 0: continue
        X = x0+v*(t-bz)*2.2; Y = yy+3*math.sin(t*1.5+i); f = 1 if v > 0 else -1; c.save(); c.translate(X, Y); c.scale(kk*q*f, kk*q); ip = 44+20*math.sin(t*.9+i); ince(c, [(26, -8), (30, ip*.5), (27+4*math.sin(t+i), ip)], 'toprak', (.8, 1., .8)); isik_hale(c, 27+4*math.sin(t+i), ip, 26, 'isik', .95); koy(c, daire(27+4*math.sin(t+i), ip, 4.2), duz('isik'), [('kor', 1.4)]); koy(c, yol([(-32, -8, 1), (-20, 7), (18, 7), (36, -10, 1), (0, -3)]), duz(('toprak', 'asi', 'mor')[i % 3]), [('krem', 2.4)], ('is_', 1)); insan(c, -4, -2, .92, ('nar', 'turkuaz', 'kum')[i % 3], t, i, 0, False, sac='is_'); c.restore()
    c.restore(); return ustune(O, m.al())[..., :3].copy()
def basa(k, t):
    """filmin başındaki aynı kare"""
    a = Z['H01'][0]; s_a.sehirler(k, min(43.3+(t-a+1.2)*.9, Z['A06'][0]-.25))
def parlak_son(k, t):
    """ikinci şehir: göz alır, sonra ışık çekilir"""
    S = k.S; a, b = Z['H02']; bl = kel('H02', 'Bilmeyene'); pr = kel('H02', 'parlak'); g = ara(t, a-.6, a+4.5); s = ara(t, pr-.3, pr+.9); d = ara(t, b+.05, b+1.5); z = 1.02+.78*g; X = 1420; Y = 520; c = k.c; c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-(960+(X-960)*g), -(540+(Y-540)*g)); c.save(); c.translate(*L); c.scale(1.02, 1.02); g < .95 and sade(c, t); c.restore(); c.save(); c.translate(X, Y); c.scale(1.02, 1.02); halkali(c, t, parla=1+.8*s*(1-d)); c.restore(); r = _rs(3)
    for i in range(12): f = t*1.1+i*1.9; q = max(0, math.sin(f))**5*(.35+.65*s)*(1-d)*g; q > .03 and isik_hale(c, X+r.uniform(-330, 330), Y+r.uniform(-330, 330), 70*q+14, 'beyaz', q)
    s*(1-d) > 0 and isik_hale(c, X, Y, 620*s, 'isik', .62*s*(1-d)); c.restore(); O = taban(k.al(), S, ('su', 'kum', .35), .42)
    if d > 0: O = Harita(S).tarak(0, 74, 0, 96*d, 12).bas(O).astype(f32); gr = O.mean(-1, keepdims=True); O = np.clip(O*(1-.66*d)+(gr*np.array((.40, .35, .46), f32))*.66*d, 0, 255).astype(np.uint8)
    return O
def adsiz(k, t):
    """kâğıda yalnız altın şehir geçti; öteki suda kaldı, adsız"""
    c = k.c; a = Z['H04'][0]; u = ara(t, Z['H03'][0]+.4, a+.6); c.save(); c.translate(960, 540); z = 1.0+.28*u; c.scale(z, z); c.translate(-960+460*u, -540+20*u); c.save(); c.translate(*L); c.scale(1.02, 1.02); sade(c, t); c.restore(); c.restore()
def meclis(k, t):
    """karanlık su; ışıklar on kralın oturduğu düzende toplanır"""
    c = k.c; a, b = Z['H04']; ze = kel('H04', 'Zeus'); ce = kel('H04', 'Akılları'); bu = kel('H04', 'Bütün'); kt = kel('H04', 'Kitap'); a5, b5 = Z['H05']; so = b5+.06; ka = 1 if t < so else max(0, 1-(t-so)/.16); c.drawPaint(boya('dalga', GECE, 1.5, 0, (min(t, so)+max(0, t-so)*.25)*14)); c.drawPaint(duz('gece', .45+.25*(1-ka))); u = ara(t, a-1, b5); z = 1.0+.10*u; c.save(); c.translate(960, 590); c.scale(z, z); c.translate(-960, -590)
    g = ara(t, ze-.2, ze+1.6)*(1-ara(t, bu+1.2, bu+3.4))*ka
    if g > 0: c.saveLayerAlpha(None, int(150*g)); c.save(); c.translate(960, 660); c.scale(.46, .46*.42); halkali(c, t); c.restore(); c.restore()
    nz = 1+.05*math.sin(t*1.7); q = ara(t, ze-.1, ze+1.3)*ka; X, Y = 960, 210+60*ara(t, bu, b)
    if q > 0: isik_hale(c, X, Y, 460*nz*q, 'isik', .75*q); isik_hale(c, X, Y, 170*nz, 'beyaz', .95*q); c.save(); c.clipRect(skia.Rect.MakeLTRB(-200, 380, 2200, 1300)); isik_hale(c, 960, 640, 600, 'isik', .22*q); c.restore()
    for q_, i in KON:                                                                                                                 # C06'daki on yer
        x, y = 960+640*math.cos(q_), 660+250*math.sin(q_); j_ = (i*3) % 10; s = ara(t, bu-.2+j_*.15, bu+.8+j_*.15); b_ = (1.25, .7, .95, .6, 1.1, .8, 1.3, .65, 1., .75)[i]; y += (-26, 34, 10, -40, 20, 44, -12, 30, -30, 8)[i]; x += (30, -46, 12, 60, -20, 38, -56, 18, -8, 44)[i]; e = s*ka
        if e <= 0: continue
        dx = (960-x)*.05*ara(t, kt, b); f = 1+.10*math.sin(t*2.1+i*1.3); y1 = y-60-420*(1-s)**2; isik_hale(c, x+dx, y1, 150*f*b_, ('isik', 'zirnik', 'acik')[i % 3], .62*e); isik_hale(c, x+dx, y1, 46*f*b_, 'beyaz', .95*e); [c.drawPath(serit([(x+dx-w, y+44+j*17), (x+dx, y+46+j*17+3*math.sin(t*2+j+i)), (x+dx+w, y+44+j*17)], (.3, 3.2, .3), 12), duz('isik', .5*e*(1-j*.22))) for j, w in enumerate((58, 40, 26))]
    c.restore();
SON_ = 1e9
def ekle(ek):
    global SON_
    import json, film; SON_ = json.load(open(film.SES+'/zaman.json'))['_D'][0]; z, k = Z, kel
    ek('isikli', isikli, z['G01'][0]-1.2, 'bat', 1.9, par=.06); ek('liman_b', liman_b, z['G02'][0]-.5, 'tarak', 2.2, aci=-90, duzB=True); ek('heykel', heykel, k('G02', 'Tapınağında')-.6, 'damla', 1.8, x=960, y=440, esnek=.3); ek('donanma', donanma, z['G03'][0]-.6, 'tarak', 2., aci=180); ek('ayna_iki', ayna_iki, z['G04'][0]-.9, 'erit', 1.8, guc=9); ek('ayna', ayna, z['G06'][0]-.9, 'tarak', 2.0, aci=90)
    ek('basa', basa, z['H01'][0]-1.1, 'bat', 2.2, su=('su', 'kum', .35)); ek('parlak_son', parlak_son, z['H02'][0]-.4, 'erit', .8); ek('kart_son', kart, z['H02'][1]+.35, 'kagit', 1.4, par=.05); ek('adsiz', adsiz, z['H03'][0]-.6, 'kalk', 1.9); ek('meclis', meclis, z['H04'][0]-.9, 'bat', 2.0, par=.05); ek('sonsayfa', s_h.sonsayfa, k('H04', 'Kitap')+.3, 'kagit', 2.2, par=.05)

"""178r ve 170r kesiklerini oynatan hazır çağrılar (sahneden: from sb_oynat import alev, duman, gemi, ad_seridi)."""
from motor import *
def alev(K, n, x, y, kam, sc=1., t=0., tohum=0, a=1.):
    """s_alev_n (1..6): dibi (x,y)'de sabit, ortası ve ucu salınır. y'yi damın 1-2 birim altına ver (dip son 3 birimde söner)"""
    p = parca(f's_alev_{n}'); x0, y0, w, h, d = p.x0, p.y0, p.en, p.boy, p.mil[1]; s1, s2 = gur(t, tohum, 1.6), gur(t, tohum+3, 2.3); I = [(x0+w*.15, d), (x0+w*.85, d), (x0+w*.5, y0+h*.55), (x0+w*.5, y0+h*.08)]; G = [I[0], I[1], (I[2][0]+w*.05*s1, I[2][1]), (I[3][0]+w*.13*s2, I[3][1]-h*.05*s1)]; return koy(K, p, x, y, kam, sc, sy=1+.05*s1, kukla=(I, G), a=a)
def duman(K, n, x=None, y=None, kam=None, sc=1., t=0., tohum=0, a=1.):
    """s_duman_n (1..4): dibi sabit, tepesi yavaş salınır. x,y verilmezse 170r'deki kendi yeri"""
    p = parca(f's_duman_{n}'); x0, y0, w, h = p.x0, p.y0, p.en, p.boy; s = gur(t, tohum, .35); I = [(x0+w*.4, y0+h*.97), (x0+w*.6, y0+h*.97), (x0+w*.5, y0+h*.5), (x0+w*.5, y0+h*.05)]; G = [I[0], I[1], (I[2][0]+w*.03*s, I[2][1]), (I[3][0]+w*.10*s, I[3][1]-h*.03*s)]; return koy(K, p, x, y, kam, sc, kukla=(I, G), a=a)
def gemi(K, x, y, kam, sc=.4, t=0., yelken=False, isaret=0., gece_=0.):
    """s_gemi: (x,y) su çizgisinin ortası, gemi SAĞA bakar. isaret 0..1: kıçtaki sepette ateş (K03). gece_: bütün kareyi, gemi konduktan sonra ve ateşten önce geceye çevirir. Suyu iki yana 180*sc birim taşar: kıyıdan o kadar uzağa koy"""
    rot = .018*math.sin(t*1.1); y = y+1.6*sc*math.sin(t*1.5); koy(K, 's_gemi_yelken' if yelken else 's_gemi', x, y, kam, sc, rot)
    if gece_ > 0: K[0][:] = gece(K[0], gece_)
    if isaret > 0: dx, dy = (12-176)*sc, (162-350)*sc; fx, fy = x+dx*math.cos(rot)-dy*math.sin(rot), y+dx*math.sin(rot)+dy*math.cos(rot); ex, ey = ek_(kam, fx, fy-22*sc); isik_noktasi(K[0], ex/S, ey/S, 110*sc*kam[2]/3.4*isaret, .7*isaret, (.25, .55, 1.)); alev(K, 6, fx, fy, kam, .48*sc*isaret, t, 9)
    return K
def ad_seridi(K, kam, x=337., y=551., sc=1., rot=0., dus=None, golge=.5):
    """boş şerit + PRIAMVS harfleri, birlikte taşınır (x,y: şeridin mili; varsayılan 178r'deki kendi yeri).
    dus: {i: (u, xs, ys, rs)} i=1..7 harf; u 0..1 düşüş payı; xs,ys,rs konacağı yer ve dönüş. Düşen harf altına döner (siyah harf koyu kumda görünmez). Harfleri aynı anda düşürme: R ile I birlikte inerken bir an PARIS okunuyor; V, M, I, R, S, A, P sırasıyla düşür"""
    s = parca('s_serit_priamvs'); koy(K, s, x, y, kam, sc, rot, golge=golge); c, n = math.cos(rot), math.sin(rot)
    for i in range(1, 8):
        p = parca(f's_harf_{i}'); dx, dy = (p.mil[0]-s.mil[0])*sc, (p.mil[1]-s.mil[1])*sc; hx, hy = x+dx*c-dy*n, y+dx*n+dy*c; u, xs, ys, rs = (dus or {}).get(i, (0, hx, hy, rot))
        if u <= 0: koy(K, p, hx, hy, kam, sc, rot)
        else: g = u*u; koy(K, p, hx+(xs-hx)*u, hy+(ys-hy)*g, kam, sc*(1+.12*u), rot+(rs-rot)*u, golge=golge, dolu=((.60, .80, .915), float(sg(u, .05, .8))))
    return K

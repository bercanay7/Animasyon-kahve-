"""Bütün at tek çağrıda: gövde, baş, gözler, kapak birbirine göre yerinde kalır.
  from at import at
  at(K, kam)                                              levhadaki yerinde (mızraksız)
  at(K, kam, x, y, sc, rot, bakis=SOL, kirp=.2, bas=-.08, ac=.6, gozler=1.)
(x,y): ön ayakların arası (mil 1800,3870), dünya birimi. bas: başın ensede dönmesi (radyan; - yukarı/geri, + aşağı; ±.12 içinde dikiş görünmez). ac: kapak 0..1. gozler: açıklıktaki gözler 0..1.
ard=True: ÖZGÜN levhanın ('levha') üstünde, at kendi yerindeyken başı oynatıyorsan ver; alttaki eski başı kapatır. levha_z'de ve öteki levhalarda verme.
Dönen: yer(P) -> atın kendi levhasındaki bir noktanın şimdiki dünya yeri (kamera ve mızrak için)."""
import numpy as np, motor as M
from at_goz import at_yuz, at_gozler, MIL, SAG, SOL, BIZ, ASAGI, YUKARI, bebek
from at_kapak import kapak, mizrak, _yer, AYAK
def at(K, kam, x=None, y=None, sc=1., rot=0., bakis=SAG, kirp=0., bas=0., ac=0., gozler=0., icbakis=(0., .1), sasir=0., golge=0., t=0., ard=False):
    x = AYAK[0] if x is None else x; y = AYAK[1] if y is None else y; yer = lambda P: _yer(np.asarray(P, np.float64), x, y, sc, rot); en = yer(MIL); g = kam[2]*M.S*sc
    if ard: M.koy(K, 'l_at_ard', kam=kam)
    if bas:
        M.koy(K, 'l_at_govde', x, y, kam, sc, rot, golge=golge)
        if g > 1.6: M.koy(K, 'l_at_boyun', *en, kam, sc, rot)
        at_yuz(K, kam, bakis, kirp, *en, sc, rot+bas, sasir)
    else:
        M.koy(K, 'l_at', x, y, kam, sc, rot, golge=golge); (at_yuz if g > 1.6 else at_gozler)(K, kam, bakis, kirp, *en, sc, rot, sasir)
    if ac > .002 or g > 1.6: kapak(K, kam, ac, x, y, sc, rot, gozler, icbakis, t=t)
    return yer

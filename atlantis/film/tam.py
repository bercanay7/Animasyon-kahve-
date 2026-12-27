"""Bütün film: sahne listesi gerçek sese göre. SON['t'] filmin sonu."""
import importlib
from film import *
SURE = film_saati(); SON = {'t': SURE}
import s_a
from s_b2 import *
def _al(ad):
    try: return importlib.import_module(ad)
    except ModuleNotFoundError as e:
        if e.name != ad: raise
        return None
def canak_yeri(t):
    """Sais'teki su kabının o andaki ekran yeri"""
    s, X, Y = sais_kam(t); return dict(x=960+(960-X)*s, y=540+(950-Y)*s, rx=226*1.95*s, ry=54*1.95*s)
def kur():
    z, k = Z, kel; F = [Sahne('sehirler', s_a.sehirler, 0, 0)]; ek = lambda ad, f, t0, gec=None, sure=1.6, **q: F.append(Sahne(ad, f, t0, 0, gec, sure, **q))
    ek('kart', kart, z['A07'][1]+1.5, 'kagit', 2.6, par=.05); ek('murekkep', murekkep, z['B01'][0]-.55, 'damla', 1.9, x=960, y=500, par=.05)
    ek('kapi', solon_kapi, z['B02'][0]-1.0, 'damla', 2.2, x=1290, y=540, esnek=.3); ek('gemi', solon_gemi, k('B02', 'bir gemi')-.1, 'tarak', 2.3, aci=0, duzA=True); ek('nil', nil, z['B03'][0]-.5, 'damla', 2., x=960, y=1000, serpme=7); ek('sais', sais_cocuk, k('B03', 'Eskilerden')-.9, 'tarak', 2.2, aci=-90, duzB=True)
    ek('kiyi', kiyi, z['B06'][0]-.6, 'kap', 2.3, ters=True, **canak_yeri(z['B06'][0]-.6)); ek('duvar', yazi_duvar, z['B07'][0]-.7, 'bat', 1.8)
    for m in ('s_c', 's_d', 's_e', 's_g'):
        M = _al(m); M and M.ekle(ek)
    for a, b in zip(F, F[1:]): a.t1 = b.t0
    F[-1].t1 = SURE; FILM[:] = F; q = s_a.a_zaman(); HALKA[:] = [(*s_a.L, q['d1'], 1.), (*s_a.Rr, q['d2'], 1.)]
kur()
if __name__ == '__main__': [print(s.ad, round(s.t0, 2), round(s.t1-s.t0, 2), s.gec) for s in FILM]

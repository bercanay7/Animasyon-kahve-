from s_F2_bak import *
import oyun as O, s_F2_yuz as Y
def kal(k, e, yas=0., t=1.):
    K = levha('levha_zg').ciz(k)
    for no in ('08', '06', '07', '05', '04', '03', '02', '01', 'bekci'):
        ad = 'l_kisi_'+no if no != 'bekci' else 'l_bekci'
        if no in ('02', '06', 'bekci'): Y.bas(K, no, kam=k, e=e, yas=yas, golge=.35); continue
        if no in Y.YUZ:
            p = parca(ad); P_, Q_ = O.omurga(p, t, 0, 0, 1., 1); koy(K, ad, kam=k, golge=.35, kukla=(P_, Q_)); b = parca('sF2_b'+no); hx, hy, ha = O.tasi(P_, Q_, *b.mil); Y.bas(K, no, hx, hy, k, 1., ha-.10*(1-e)+.08*e, e=e, yas=yas, golge=.2)
        else: O.kisi(K, ad, k, t, golge=.35)
    return K
if __name__ == '__main__':
    L = []
    for e, y in ((0., 0.), (.5, 0.), (1., 0.), (1., .7)): K = kal((2010, 1890, 2.7), e, y); L.append((f'e {e} yas {y}', bitir(K[0], 3)))
    yaz(L, O_+'ifade.jpg', 2, 1280)

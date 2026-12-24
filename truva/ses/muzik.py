"""Truva: filmin müziği ve ses kurgusu. Tek komut:  /root/.venv-buyut/bin/python3 muzik.py
  Bütün anlar ../zaman.json'dan (film/zaman.py) sözcük kimliğiyle gelir; dosya değişince yeniden çalıştırmak yeter, değişmeyen bölüm önbellekten gelir.
  python3 muzik.py C F      yalnız bu bölümleri hazırlar   ·   SINIR=50 python3 muzik.py   50 sn sonra durur, yeniden çağrılınca sürer   ·   python3 muzik.py anlar   yalnız anlar.json
  Görüntüyle eşleme: sahne dosyalarında (film/s_*.py) adı olan an oradan okunur (goruntu.py); sahne değişince aynı komut sesi yeni kareye oturtur. python3 goruntu.py: sarsıntı sarsıntı denetim
Çıktı (VERI/ses): muzik.wav = muzik_calgi.wav + muzik_efekt.wav (çocukların şarkısı çalgıda, demir efektte); muzik_demir.wav ayrıca (miks demiri kısmasın diye)

FİKİR. Tek ezgi var: kapıda çocukların söylediği (cocuk_1.mp3; re majör, sekizlik birimle):
   A (açık):  fa#. mi fa# mi do# | mi — mi        K (kapalı):  fa#. mi fa# mi do# | re — re
Film onu baştan beri fon müziği olarak çalar. Bağırsak telli lir ve lavta gerçeğin, altın telli çeng uydurulan masalın sesidir.
  Kayıp re: K cümlesinin sonu "mi do# re"dir. B'de üç isimden Truva mi, Priamos do#; üçüncüsü çalınmaz (boğuk tel). O re Sinon'dur: masalda "Benim adımdı"ya aldatıcı akorla düşer, ikinci donma onu do#'te keser,
  "Üçüncüsü benim. Sinon."da ilk kez kendi evinde (re majör) çınlar. Bitiş ekranında ezgi do#'te kalır.
  Dört duruş = dört donma: müzik, ortam ve söz aynı örnekte kesilir, demire kadar tam sessizlik; müzik kaldığı notadan sürer. Bekleme her seferinde kısalır: 1) fa#'in ortasında  2) do#'te kesilir; ikisi de görüntüyle birlikte döner
  3) do#'te kesilir, demirden sonra, görüntü daha donukken döner  4) demirin hemen ardından re yükselir. İtirafta iki eski kayıt çıplak çalınır (Z['KAYIT']): müzik "benim sesimle"yle biter, L04'le yeniden girer."""
import os
if os.environ.get('ISCI'): os.environ.update(OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1')
import sys, json, time, hashlib, inspect
from calgi import *
import calgi as CL
sys.path.insert(0, f'{KOK}/../film')
import zaman as Z
if os.environ.get('ZAMAN'):                              # deneme: başka bir zaman dosyası
    Z.Z = json.load(open(os.environ['ZAMAN'])); Z.C, Z.DURMA, Z.DUR = Z.Z['C'], [tuple(q) for q in Z.Z['DURMA']], Z.Z['DUR']; Z.VDUR = Z.DUR+sum(s for _, s in Z.DURMA)
A, VDUR, DUR = Z.A, Z.VDUR, Z.DUR
from goruntu import G as GO, GL, YEDEK
CIK = os.environ.get('CIKTI', VERI); ANF = os.environ.get('ANLAR', f'{KOK}/anlar.json')
# ───────────────────────────────────────────── zaman ─────────────────────────────────────────────
DON = (None, None, .50, .22)                             # donmada müzik demirden kaç sn sonra döner (görüntü daha donukken); None: ancak görüntü yürüyünce
hik = lambda v: Z.hikaye(v)[0]                           # video -> hikâye
DEM = list(Z.Z['DEMIR']); DH = [hik(v) for v in DEM]     # demir: video ve hikâye zamanı
D = [d for d, _ in Z.DURMA]; SD = [s for _, s in Z.DURMA]; DV = [d+sum(SD[:i]) for i, d in enumerate(D)]          # donmalar: hikâye anı, süre, video anı
DO = [next(v-a for v in DEM if a <= v <= a+s) for a, s in zip(DV, SD)]                                               # demirin donmanın içindeki yeri
SUS = [s if k is None else min(s, o+k) for s, o, k in zip(SD, DO, DON)]                                               # müziğin susma süresi: 1,5 · 1,4 · 0,9 · 0,8
KAL_ = [s-u for s, u in zip(SD, SUS)]                    # donmanın müzikle geçen kısmı müziğin zamanına girer
_t = lambda t: A(t) if isinstance(t, str) else float(t)
e = _t                                                   # efekt izi hikâye zamanında yaşar: dört donmada da donar
def m(t): t = _t(t); return t+sum(k for d, k in zip(D, KAL_) if t > d+1e-6)
KAPI = [d for d in DH if A('I03') < d < A('I08')]        # kapıdaki dört demir (hikâye)
ILK = [d for d in DH if d < A('A04')]                    # kancadaki demir + dört haberci
def kapi():
    """eşik: atın duruşları, çekişler, şarkının susup başladığı anlar (hikâye zamanı).
    1) şarkı atın durmasıyla susar, geç döner  2) onu demir keser, çabuk döner  3) demirin üstünden susmadan geçer  4) demirden sonra yükselir"""
    k = KAPI; b = {}; s = 's_I'; b['I03_at_durur'] = GO(s, 'tJ1', min(A('I03@durdu')+.05, k[0]-.40)); b['I03_sarki_susar'] = b['I03_at_durur']+.04; b['I02_sarki_baslar'] = b['I03_sarki_susar']-(P_[2][0]-P_[0][0]+5*.232); b['I02_tekerlek_doner'] = GO(s, 'tSRK', A('I02@şarkı'))-.1
    b['I05_cekerler'] = GO(s, 'tCK', A('I05@Çektiler')); b['I05_at_durur'] = GO(s, 'tJ2', min(A('I05@durdu')+.05, k[1]-.22)); b['I05_sarki_susar'] = k[1]-.06; b['I05_sarki_gec_baslar'] = b['I05_sarki_susar']-(P_[3][7]-P_[3][0]+.12)
    b['I06_sarki_cabuk_baslar'] = GO(s, 'tBU', max(A('I06@Bu'), k[1]+.5))+.02; b['I06_cekerler'] = GO(s, 'tCK3', min(A('I06$')-.25, k[2]-1.1)); b['I06_at_durur'] = GO(s, 'tJ3', k[2]-.24)
    b['I07_cekerler'] = GO(s, 'tCK4', min(A('I07$')+.05, k[3]-.7)); b['I07_at_durur'] = GO(s, 'tJ4', k[3]-.24); b['I08_sarki_yukselir'] = k[3]+.16; b['I08_cekerler'] = GO(s, 'tSOY', A('I08@söylediler'))+.10; return b
# çocuk kaydındaki dört cümle: sekizlik (u) -> kayıttaki saniye (perde ve zarf ölçümü). 1 ve 3 açık (mi), 2 ve 4 kapalı (re)
P_ = [{0: .25, 3: 1.03, 4: 1.23, 6: 1.67, 7: 1.91, 8: 2.12, 12: 3.02, 14: 3.45, 16: 3.97}, {0: 3.97, 3: 4.72, 4: 4.94, 6: 5.37, 7: 5.65, 8: 5.88, 12: 6.65, 14: 7.05, 16: 7.60},
      {0: 7.60, 3: 8.35, 4: 8.53, 6: 8.95, 7: 9.17, 8: 9.40, 12: 10.23, 14: 10.60, 16: 11.06}, {0: 11.06, 3: 11.88, 4: 12.03, 6: 12.45, 7: 12.73, 8: 12.95, 12: 13.72, 14: 14.30, 16: 14.72}]
KY = list(Z.Z.get('KAYIT', {}).values()); KY_A = (max(c['e'] for c in Z.C.values() if c['e'] <= KY[0]['s']), min(c['s'] for c in Z.C.values() if c['s'] >= KY[-1]['e'])) if KY else None      # iki eski kayıt; önündeki sözün bitişi, ardındaki sözün başı (hikâye)
def anlar():
    """görüntüyle ses aynı kareye otursun: {ad: hikâye zamanı}. GO(sahne, değişken, yedek): sahnedeki an; bulunamazsa sözcüğe bağlı yedek"""
    a = {}; d0 = ILK[0]; S_ = Z.Z['SAHNE']; ara = lambda x, y, n: np.linspace(_t(x), _t(y), n); sira = lambda ad, L: a.update({f'{ad}_{i+1}': t for i, t in enumerate(L)})
    # A
    s = 's_A'; a['A_tekerlek_durur'] = GO(s, 'tDURUS', d0-.72); a['A_demir'] = d0; a['A02_beyaza_dalis'] = GO(s, 'tDIS', A('A02')-.06); a['A02_ip_gerilir'] = GO(s, 'tCEK', A('A02@çektiler')); a['A03_durur'] = GO(s, 'tDUR', A('A03@durdu')); sira('A03_demir', ILK[1:])
    a['A03_karna_dalis'] = GO(s, 'tIC', A('A03@içinden')); a['A03_kapak_aralanir'] = GO(s, 'tDM', A('A03@demir'))-.16; a['A03_ip_gerilir'] = GO(s, 'tC2', A('A03@çektiler')); a['A04_yuz_1'] = GO(s, 'tY1', A('A04')-.30); a['A04_yuz_2'] = GO(s, 'tY2', A('A04@aptal')-.12); a['A04_yuz_3'] = GO(s, 'tY3', A('A04@mıydı')-.10); a['A05_ata_kesme'] = GO(s, 'tAT', A('A05')-.16)+.09; a['A05_goz_bebegi'] = GO(s, 'tB', A('B01')-.5)-.10
    # B
    s = 's_B'; u = GO(s, 'tS', A('B03$')); a.update(B02_sayfa=GO(s, 'tSY', A('B02')-.13), B02_dize=GO(s, 'tV', A('B02@Vergilius'))-.16, B02_dize_biter=GO(s, 'tYZ', A('B02@yazdı'))+.44, B02_yukari=GO(s, 'tYUK', A('B02@yazdı')+.62), B02_firin=GO(s, 'tER', A('B02@resmini')-.14), B02_mine=GO(s, 'tEB', A('B02@yaptı')+.22))
    sira('B02_serit', [GO(s, 'tU1', A('B02@üç')-.10), GO(s, 'tU2', A('B02@isim')+.06), GO(s, 'tU3', A('B02@var')+.06)]); a.update(B03_truva=GO(s, 'tT', A('B03@şehrin'))-.16, B03_priamos=GO(s, 'tP', A('B03@Biri#2'))-.03, B03_golge=u+.20, B03_gizli_isim=u+.40, B03_deniz=u+.62)
    # C
    s = 's_C'; sira('C01_centik', GL(s, 'CEN', ara('C01@on', A('C01@kuşattı$')-.10, 10))); u = GO(s, 'tACT', A('C02@açtılar')); a.update(C02_parmaklik=u-.14, C02_parmaklik_2=u+.06, C02_parmaklik_tepe=u+.34, C02_cocuk_kosar=A('C02@kumsala')+.30, C01_dalis=GO(s, 'tDAL', S_['C']+.40), C01_gemiler_silinir=GO(s, 'tKI', A('C01@ki'))-.26, C02_kalabalik=A('C02@Çoluk'), C03_migfer=GO(s, 't3', A('C03'))+.72, C03_cadir=GO(s, 'tASL', A("C03@Aşil'in"))+.10, C03_gemiler=GO(s, 'tGEM', A('C03@gemiler'))+.10)
    a['C04_golge'] = GO(s, 'tGOL', min(A('C03$')+.08, A('C04')-.98))+.34; a['C04_dans_durur'] = a['C04_golge']+.10; a['C04_toynak'] = GO(s, 'tBEY', A('C04')-.07); sira('C04_tok', GL(s, 'tVUR', [A('C04@Tahtadan'), A('C04@Tahtadan')+.27])[:2]); a.update(C04_at=A('C04@at'), C04_dag=GO(s, 'tCIK', A('C04@dağ')-.10), C04_bas=GO(s, 'tVAR', A('C04@dağ')+.88))
    a.update(C05_kapi=GO(s, 'tICE', A('C05@içeri'))+.05, C05_dagilir=GO(s, 'tCKT', A('C05@çıktı'))+.02, C05_dalga=GO(s, 'tATA', A('C05@atalım'))+.02, C05_alev=GO(s, 'tYAK', A('C05@yakalım'))+.02, C05_burgu=A('C05@delip')+.08, C05_burgu_durur=A('C05$')+.89, C04_mine_duser=GL(s, 'tVUR', [A('C04@Tahtadan')])[0]+.68)
    a.update(C06_aralanir=GO(s, 'tACI', min(A('C06@bakmak')-.16, A('C06@en')-.5)), C06_kapanir=GO(s, 'tKPN', A('C06@akıllarına')-.05)+.10, C06_kacis=GO(s, 'tKAC', A('C06@geldi')-.03), C06_kacis_sarsar=GO(s, 'tKAC', A('C06@geldi')-.03)+.20, C06_icerde_fisilti=A('C06$')+.34)
    # D
    s = 's_D'; q = GO(s, 'ADIM', 8/30); w = GO(s, 'dK2', A('D01@indi')+.02-4*q); a.update(D01_kosar=S_['D']+.02, D01_kapi=GO(s, 'dK1', w-.807), D01_sicrar=GO(s, 'dSic', w-.337), D01_iner=GO(s, 'dIn', A('D01@indi'))+.02, D01_mizrak_yere=GO(s, 'dR', A('D01@rahip'))+.02); sira('D01_adim', [w+k*q for k in range(4)])
    a.update(D03_karanlik=GO(s, 'd3', A('D03'))-.03, D03_gozler=GO(s, 'dAd', A('D03@adam')), D03_alev=GO(s, 'dAlev', A('D03@başka')-.03), D03_alev_biter=GO(s, 'd3e', A('D03$'))-.06, D05_yaylanir=GO(s, 'dKal', A('D05@kaldırıp')), D05_firlar=GO(s, 'tF', A('D05@fırlattı')+.02), D05_saplanir=GO(s, 'tS', min(A('D05@fırlattı')+.29, A('D06')-.5)))
    a.update(D06_inilti=GO(s, 'dIn6', A('D06@inledi'))+.02, D07_sopalar_kalkar=GO(s, 'dBiri', A('D07@biri'))-.06, D07_truva=GO(s, 'dTru', A('D07@Truva')), D07_yarida_kalir=GO(s, 'dAya', A('D07@ayaktaydı'))+.37, D08_bagiris=GO(s, 'dBag', A('D08@bağırış')), D08_savrulur=S_['E']-.10)
    # E
    s = 's_E'; a.update(E01_ip=GO(s, 'tYAK', A('E01@yakala')), E01_itme=GO(s, 'tELL', A('E01@Elleri'))+.10, E01_duser=GO(s, 'tDUSUS', A('E01@üstü')-.05), E02_ususur=GO(s, 'tUSU', A('E02@üşüş')), E02_taklit=GO(s, 'tYAR', A('E02@yarış'))+.45, E03_bas_kalkar=GO(s, 'tKAL', A('E03@kaldır')), E04_kalabalik_susar=A('E04')-.25)
    a.update(E05_dogrulur=GO(s, 'tDUS', A('E05@Düşman')), E05_altin_iplik=A('E05@Ne'), E06_krala=GO(s, 'tDON_IP', D[0]+.34)); sira('E05_kulak', GL(s, 'VAR', [A('E05@anlatacağım')+.5+.55*i for i in range(6)])); sira('E06_hop', GL(s, 'tHOP', [D[0]-1.15, D[0]-.65, D[0]-.15]))
    # F
    s = 's_F1'; a.update(F01_muzik_doner=D[0], F01_iplik_duser=GO(s, 'tVE', A('F01@ve')+.06), F03_cekis_1=GO(s, 'tISR', A('F03@ısrar')), F03_cekis_2=GO(s, 'tETT', A('F03@etti')), F03_iplik_kalkar=GO(s, 'tANL', A('F03@anlat')), F04_dalga=GO(s, 'tDEN', A('F04@deniz'))+.32, F04_dalga_2=GO(s, 'tKAL', A('F04@kalkıyordu'))+.36, F05_apollon=A("F05@Apollon'a"))
    q = A('F06@Kâhin#2')+.02; w = np.cumsum((.42, .35, .30, .25, .21, .19, .17, .16, .15, .14)); sira('F06_gun', GL(s, 'GUNB', q+w/w[-1]*(A('F06@Sonra')-.10-q))[:10]); a.update(F03_uc_cikar=GO(s, 'tCIK', A('F03')-.30), F03_baslar_doner=GO(s, 'tDN', A('F03@ısrar')-.03), F04_denize_kesme=GO(s, 'tKES', A('F03@dediler')+.76), F06_serit_supurur=GO(s, 'tF0', A('F06@söyledi')+.04)); q = A('F03@Truvalılar'); sira('F03_el', GL('s_F1_halk', 'TUT', [q-.02, q+.09, q+.19]))
    a.update(F06_isim=A('F06@söyledi'), F07_rahat_nefes=A('F07@rahat'), F07_benim_adimdi=A('F07@adımdı'), F07_bicak_golgesi=GO('s_F2_ad', 'tGLG', A('F07@adımdı')+.10), F12_tac_kayar=GO('s_F2_sarilma', 'tKOP', D[1]-.40))
    s = 's_F2_masal'; u = GO(s, 'tGOT', A('F08@götürecekleri')); a.update(F08_cekis_1=u+.04, F08_cekis_2=u+.42, F08_ip_kopar=GO(s, 'tKOP', A('F08@koparıp'))+.03, F08_tel_1=GO(s, 'tKOP', A('F08@koparıp'))-.36, F08_tel_2=GO(s, 'tKOP', A('F08@koparıp'))-.17, F08_camur=GO(s, 'kDUS', A('F08@Bütün')+.10)+.06, F08_sazlar=A('F08@sazların'), F08_mizrak=GO(s, 'tYAT', A('F08@yattım'))-.22, F08_gemiler_gider=GO(s, 'tYEL', A('F08@yelken')))
    a.update(F09_ev_toz=GO(s, 'tEVI', A('F09@evim'))+.02, F09_yol_toz=GO(s, 'tDNC', A('F09@dönecek')), F09_cocuk_toz=GO(s, 'tCOC', A('F09@Çocuklarımı'))+.24, F09_dagilir=GO(s, 'tACI', A('F09$')+.10))
    s = 's_F2_gercek'; a.update(F10_agladi=A('F10$')+.25, F10_damla_kopar=GO(s, 'tDM', min(A('F11')-.35, A('F10')+1.75)), F11_damla_yere=GO(s, 'tVR', A('F11@şimdi')-.06), F11_dugum_cozulur=GO(s, 'tCZ', A('F11@çözdürdü'))+.02, F11_ip_duser=A('F11$')+.14, F12_asa=GO(s, 'tAR', A('F12@Artık'))+.46, F12_sarilir=GO(s, 'tBZ', A('F12@bizdensin'))+.06, F13_tac_duser=GO(s, 'tTAC', A('F13')-.12), F13_ip_dolanir=GO(s, 'tBO', A('F13@ellerini')-.03)+.10, F13_ip_sikar=GO(s, 'tSI_', A('F13@çözmez')+.50)+.02)
    # G
    s = 's_G'; a.update(G02_kapak=GO(s, 'tSAV', A('G02@savaş'))+.30, G03_yanlis=A('G03@Yanlış'), G04_el_kalkar=GO(s, 'tGOG', A('G04@göğe')), G04_el_iner=GO(s, 'tIN', A('G04$')+.06), G07_muzik_susar=GO(s, 'tG7', A('G07'))+.07, G08_iplik_gecer=GO(s, 'tIPG', min(A('G08')+.05, S_['H']-1.4)), G08_iplik_baglar=GO(s, 'tIPB', min(max(A('G08$')+.04, A('G08')+1.05), S_['H']-.95)))
    s = 's_G_altin'; u = GO(s, 'tYIK', A('G06@yıkılır')); a.update(G05_karanlik=GO(s, 'tKAR', A('G05@hem')+.02), G05_burun=GO(s, 'tANDA', A('G05@anda')+.06), G06_atena=GO(s, 'tATE', A("G06@Atena'ya")), G06_mizrak=GO(s, 'tZAR', A('G06@zarar')), G06_simsek=GO(s, 'tSIM', A('G06@şehriniz')+.05), G06_sapkalar=GO(s, 'tSAP', A('G06@kazanırsınız')+.10), G06_yikilir=u+.05, G06_yikilir_2=u+.35, G06_olcu_1=GO(s, 'tBUY', A('G06@büyük')), G06_olcu_2=GO(s, 'tKAP', A('G06@kapınızdan')), G06_olcu_3=GO(s, 'tSIG', A('G06@sığmasın'))+.44, G06_zafer=A('G06@kazanırsınız'))
    # H
    s = 's_H'; u = GO(s, 'tBAS', A('H02@başlarında')); a.update(H01_alev=GO(s, 'tDOK', A('H01@kurban'))+.28, H01_tas_suya=GO(s, 'tPL', A('H01$')-.09), H02_duz=GO(s, 'tCAR', A('H02@çarşaf'))+.30, H02_su_kabarir=GO(s, 'tKAB', A('H02@su')), H02_sirtlar=GO(s, 'tIKY', A('H02@İki'))+.06, H02_yilanlar=A('H02@yılan'), H02_boyun_1=u-.02, H02_boyun_2=u+.34, H02_ibik=GO(s, 'tKAN', A('H02@kan'))-.04, H02_ibik_2=GO(s, 'tKIR', A('H02@kırmızısı'))+.02, H02_egilir=GO(s, 'tIBI', A('H02@ibikler'))+.10)
    a.update(H03_dolanma_1=GO(s, 'tDOL', A('H03@dolandılar')), H03_kase=GO(s, 'tLAO', A('H03@Laokon')-.06)+.30, H03_laokoon_kosar=GO(s, 'tKOS', A('H03@koştu')), H03_dolanma_2=GO(s, 'tDO2', A('H03@dolandılar#2')), H03_karin=GO(s, 'tGEC', min(A('H02$')+.55, A('H03')-.62)), H03_karin_biter=GO(s, 'tKIY', A('H03')-.12)+.30, H04_top_yuvarlanir=GO(s, 'tKAC', A('H04@kaçıştı'))+.11, H05_sapka_kayar=GO(s, 'tKAY', D[2]-.24), H05_sapka_yere=GO(s, 'tYER', D[2]+.21), H03_kapanir=min(GO(s, 'tSUS', A('H03$'))+1.55, A('H04')-.40), H04_irkilir=GO(s, 'tHER', A('H04')-.10)+.05, H04_kacis=GO(s, 'tKAC', A('H04@kaçıştı')), H04_fisilti=GO(s, 'tFIS', A('H04@fısıldaşmaya')))
    u = GO(s, 'tKIY', A('H03')-.12); sira('H03_top', (GL(s, 'TOP0', [u-.10, u+.42, u+.66, u+.90, u+1.04, u+1.18])+[u+1.18]*6)[1:6:2])
    u, v = GO(s, 'tONA', A('H03@ona')), GO(s, 'tDO2', A('H03@dolandılar#2')); sira('H03_halka', [u-.06, u+.22, v+.10, v+.42]); v = A('H04@atmayacaktı')
    sira('H04_agiz', GL(s, 'ZA', [A('H04@fısıldaşmaya')+.10, A('H04@başladılar')-.02, A('H04@mızrağı')-.30, v-.10, v+.46, A('H04@dediler')+.06])); a.update(H05_mizrak_firlar=GO(s, 'tATIS', A('H05')-.48), H05_mizrak_saplanir=GO(s, 'tSAP', A('H05')-.02), H05_mizrak_toz=GO(s, 'tADA', A('H05@adam')))
    # I, J
    s = 's_I'; ke, el, ac = A('I01@kendi'), A('I01@elleriyle'), A('I01@açtılar'); a['I01_at_carpar'] = GO(s, 'tSIG', A('I01@sığmadı')+.03); a['I01_ikinci_asilma'] = a['I01_at_carpar']+.54; sira('I_centik', [d+q for d, q in zip(KAPI, (.95, .62, .46, .42))]); a['I08_esige_cikar'] = GO(s, 'tSOY', A('I08@söylediler'))-.04; a['I08_yoklar'] = GO(s, 'tDRT', max(A('I08@Dördüncüde'), KAPI[3]+.4))-.10; sira('I01_tugla', GL(s, 'SOK_', [A('I01@gediği')+.05, ke+.10, ke+.22, ke+.34, el+.02, el+.12, el+.20, el+.28])); sira('I01_cokus', GL(s, 'VUR', [ke+.02, el+.04, ac-.10, ac+.05, ac+.24, ac+.42])); sira('I01_centik', np.linspace(GO(s, 'tON', A('I01@on'))-.05, GO(s, 'tYIL', A('I01@yılda$')), 10))
    a.update(I02_borazan=A('I01$')+.75, I02_tekerlek_1=GO(s, 'tTEK', A('I02@tekerlek')+.06), I02_tekerlek_2=GO(s, 'tTAK', A('I02@taktılar')+.05), I02_ip=GO(s, 'tIPG', A('I02@geçirdiler')+.04), I02_kement=GO(s, 'tBOY', A('I02@boynuna'))+.05, I02_dokunus=GO(s, 'tDOK', A('I02@dokunabilmek')+.20), I02_asilir=GO(s, 'tITI', A('I02@birbirini'))+.70, I06_celenk=GO(s, 'tCAB', A('I06@çabuk'))); u = GO(s, 'tKES', max(A('I04@Şarkı'), KAPI[0]+1.)); sira('I04_agiz', [u+.11+.13*i for i in range(5)])
    u = A('I08$'); q = min(1., (S_['J']-.26-u)/2.1); a.update(I08_halka_varir=GO(s, 'tHAL', KAPI[3]+.62), I08_kulak_kapanir=GO(s, 'tKAP', u-.10+.28*q), I08_cocuk_soyler=GO(s, 'tSAR', u-.10+.42*q), I08_kulak_acilir=S_['J']-.26); sira('I08_boru', GL(s, 'tUF', [A('I08@daha')-.02, A('I08@yüksek')+.02, A('I08@sesle')]))
    a.update(kapi()); sira('I_demir', KAPI)
    s = 's_J'; u = GO(s, 'tINA', A('J01@inanmazdı')); v = GO(s, 'tLAN', A('J01@lanetliydi')); sira('J01_omuz', [S_['J']+.55, GO(s, 'tKAD', A('J01@kadın'))+.12, GO(s, 'tBAG', A('J01@bağırıyordu'))+.62]); sira('J01_yazi', [v+.02, v+.40, v+.78])
    a.update(J01_serit=GO(s, 'tKAS', A('J01@Kassandra')), J01_kiz_yanar=GO(s, 'tGOR', A('J01@görürdü')), J01_kapak_aralanir=u-.72, J01_kapak_cekilir=u+.48, J02_yangin=GO(s, 'tYAN', A('J02@yanacak')), J02_yangin_biter=GO(s, 'tYS', A('J02@yanacak')+.62), J02_tirnak=GO(s, 'tTIR', min(A('J02$')+.44, A('J03')-.50)), J03_tirnak_kopar=GO(s, 'tKOP', min(A('J03@olmadı')+.22, A('J03@tapınaklara')-.22)))
    u = GO(s, 'tASI', A('J03@asıyorlardı')); a.update(J03_gece=GO(s, 'tGEC', min(u+.62, S_['K']-1.45)), J03_celenk=GO(s, 'tCEL', A('J03@çelenk')), J03_celenk_otekiler=u+.30, J03_celenk_boyna=GO(s, 'tBOY_', min(u+.92, S_['K']-1.10)))
    # K
    s = 's_K'; sira('K02_direk', GL(s, 'tDIREK', [A('K02@Gemiler')+q for q in (.02, .49, .75, 1.96)])); a.update(K01_mizrak_kayar=GO(s, 'tMIZRAK_KAYAR', A('K01@ilk')+.12), K01_mizrak_duser=GO(s, 'tMIZRAK', D[3]+.285), K02_yelken=GO(s, 'tARK', A('K02@arkasında'))-.10, K02_kuleler=GO(s, 'tARK', A('K02@arkasında'))+.36, K02_bas_gemi=GO(s, 'tBEK', A('K02@geceyi'))+.67, K04_el_tutar=GO(s, 'tUZ', A('K04@uzandı'))+.10, K05_yen=GO(s, 'tIP', A('K05@ip'))-.02, K03_alev_1=GO(s, 'tATE', A('K03@ateşle')), K03_alev_2=GO(s, 'tISA', A('K03@işaret'))+.02, K03_alev_3=GO(s, 'tVER', A('K03@verdiler'))+.02, K04_surgu_kipirdar=GO(s, 'tKAR', A('K04@karnındaki'))+.06, K04_surgu_kayar=GO(s, 'tSUR', A('K04@sürgüyü')+.05), K04_surgu_dayanir=GO(s, 'tDAY', A('K04$')+.02), K04_kapak_aralanir=GO(s, 'tARA', A('K04$')+.36), K06_vurus=A('K06$')+.12)
    # L
    s = 's_L_ad'; sira('L01_serit', [GO(s, 'tUC', A('L01@üç'))-.05, GO(s, 'tIM', A('L01@isim'))+.03, GO(s, 'tVA', A('L01@var'))+.03]); a.update(L01_truva=GO(s, 'tIK', A('L01@İkisini'))-.04, L01_priamos=GO(s, 'tOK', A('L01@okudum'))-.06, L01_arkasini_doner=GO(s, 'tSA', A('L01@sakladım'))-.02, L01_gizli_isim=GO(s, 'tSA', A('L01@sakladım'))+.21, L02_sinon=GO('s_L', 'tSI', A('L02@Sinon')), L02_serit_kopar=GO('s_L_ad', 'tKOP', A('L02@Sinon')+.30), L02_harf_kapanir=GO('s_L_ad', 'tKAP', A('L02@Sinon')+.70), L02_serit_cekilir=GO('s_L_ad', 'tTOP', A('L03')-.50), L03_cerceve=GO('s_L_kayit', 'tCER', A('L03$')+.12), L03_serit_1=GO('s_L_kayit', 'tK1', KY[0]['s'] if KY else A('L03$')+.5)-.24, L03_serit_2=GO('s_L_kayit', 'tK2', KY[1]['s'] if len(KY) > 1 else A('L03$')+2.)-.24, L03_iki_kivrim=GO('s_L_kayit', 'tESIT', KY[1]['e']-.07 if len(KY) > 1 else A('L04')-2.7))
    s = 's_L_cayir'; a.update(L04_sirtini_doner=GO(s, 'tDON', A('L04@önlerine')-.02), L04_onlerine=GO(s, 'tBUM', A('L04@ben#2')+.02), L04_bilek=GO(s, 'tCIK', A('L04@çıktım'))+.10, L04_altin_dokulur=GO(s, 'tKUZ', A('L04@Kuzenimdi'))+.02, L04_kuzen=A('L04@Kuzenimdi'))
    s = 's_L_sur'; u = GO(s, 'tDUV', A('L06@duvarı')+.05); a.update(L06_on_yil=GO(s, 'tY1', A('L06@yetmedi')), L06_bin_gemi=GO(s, 'tY2', A('L06@yetmedi#2')), L06_asil=GO(s, 'tY3', A('L06@yetmedi#3')), L06_damla=GO(s, 'tTIK', A('L06@duvarı')-.05), L06_duvar=u+.05, L06_duvar_2=u+.40, L06_duvar_3=u+.72, L06_centik_dokulur=GO(s, 'tY1', A('L06@yetmedi'))+.34, L06_ata_kesme=GO(s, 'tGOZ', max(A('L06$'), S_['M']-1.12)))
    # M
    s = 's_M'; sira('M01_halka', GL(s, 'tHAL', [A('M01@demir')+.02+i*.34 for i in range(4)])[:4]); u = GO(s, 'tDort', A('M02@dört')); sira('M02_levha', [u+i*.17 for i in range(4)]); sira('M05_levha', [A('M05')+i*.16 for i in range(4)]); a.update(M_geri_baslar=GO(s, 'tSar', A('M02$')+.12), M_geri_biter=Z.Z['TEKRAR']['R1']['s'], M02_karanlik=GO(s, 'tBu', A('M02'))-.10, M05_kapaga_iner=GO(s, 'tKAP', A('M05@kapatmadın')-.30), M05_kapak_aralanir=GO(s, 'tKAP', A('M05@kapatmadın')-.30)+.56, M06_masal_doner=GO(s, 'tMAS', A('M06')-.06), M06_ip_kopar=GO(s, 'tKac', A('M06@kaçtım'))+.03, M06_gemiler=GO(s, 'tGem', A('M06@Gemiler'))-.12, M06_sessizlik=GO(s, 'tDUR', A('M06$')+.05), M06_yaldiz_dokulur=GO(s, 'tDOK', A('M07')-1.95))
    a.update(M07_yuz_1=GO(s, 'tSON', A('M07')-.42)+.02, M07_yuz_2=GO(s, 'tY2', A('M07@mıydın')-.10), M07_yuz_3=GO(s, 'tY3', A('M07$')+.10), M09_kapaga=GO(s, 'tSAV', A('M09$')+.55))
    # N
    s = 's_N'; sira('N01_durtme', GL(s, 'TIK', [A('N01')-.03, A('N01')+.15])[:2]); u = GO(s, 'tPAR', min(A('N01@şu')-.03, A('N02@Kapak')-1.)); sira('N01_parmak', [u+q+.10 for q in (0, .10, .19, .29)]); u = GO(s, 'tKON', A('N02@bizimkiler')+.10); a['N02_kapak'] = GO(s, 'tACI', A('N02@açıldı')-.10); sira('N02_inis', [u+q for q in GL(s, 'KON', [0., .31, .52, .93, 1.16])]); a.update(N02_kapilar=GO(s, 'tKAP', A('N02@kapılarını')), N02_kapi_acilir=GO(s, 'tACT', A('N02@açtılar$')+.10), N02_yangin=GO(s, 'tYAN', A('N02@yandı')), N02_kule=GO(s, 'tKULE', A('N02$')+.60), N02_kule_vurur=GO(s, 'tKULE', A('N02$')+.60)+.62, N02_icerden=A('N02@içeriden'), N02_ordu=GO(s, 'tAKIN', A('N02@açtılar')-.08), N02_golge=GO(s, 'tGOL', A('N02@bastılar')), N02_goz=GO(s, 'tUYAN', A('N02@bastılar$')-.14), N03_ip_gelir=GO(s, 'tBAG', A('N03@bağladı'))-.80); u = GO(s, 'tSEH', A('N02@Şehir')); sira('N02_pencere', [u+(a['N02_yangin']-.10-u)*q for q in (.02, .42, .70, .90)])
    a.update(N03_ip_duser=GO(s, 'tCOZ', A('N03@çözmüştü'))+.71, N03_ip=GO(s, 'tBAG', A('N03@bağladı')), N03_ip_2=GO(s, 'tBAG', A('N03@bağladı'))+.30, N04_isik_kesilir=GO(s, 'tOLD', A('N04@öldürüldü'))+.05, N04_harfler_dokulur=GO(s, 'tDOK', A('N04$')+.55)); sira('N04_harf', [a['N04_harfler_dokulur']+q+.60 for q in GL(s, 'DUSS', [0., .30, .62, .92, 1.22, 1.62, 2.15])])
    w = GO(s, 'tOLD', A('N04@öldürüldü')); a.update(N04_catlar=GO(s, 'tCAT', A('N04@sunağında')+.10), N04_pul=GO(s, 'tPUL', w+.02), N04_asa=GO(s, 'tASA', w+.68), N04_sarik=GO(s, 'tSARIK', w+.82), N05_iplik=GO('s_N_serit', 'tHIK', A('N05@hikâyesine')))
    a.update(N04_dalga=GO(s, 'tKUM', A('N04@kumsalda'))+.60, N04_serit_egilir=GO(s, 'tBSZ', A('N04@Başsız'))+.05); s = 's_N_serit'; u, v = GO(s, 'tICI', A('N05@içine')), GO(s, 'tGIC', A('N05$')+1.35); a.update(N05_mesale=GO(s, 't5', A('N05')), N05_ruzgar=u-.10, N05_bez_iner=u+.32+max(.34, A('N05$')-.24-u), N05_bez_duser=v+2.37); s = 's_N'
    a.update(N05_ip_gicirdar=GO(s, 'tGIC', A('N05$')+1.35), N06_kapak_kapanir=GO(s, 'tONU', A('N06@onu'))+.22, N06_surgu_kapanir=GO(s, 'tSUR', A('N06$')+.62), son_ezgi=DUR-12.+.25); return {k: round(float(v), 3) for k, v in a.items()}
AN = json.load(open(os.environ['AN_DOSYA'])) if os.environ.get('AN_DOSYA') else anlar()          # işçi süreçler anayla aynı tabloyu kullanır: sahne dosyası o sırada değişse de
# ───────────────────────────────────────────── bölüm, izler, yerleştirme ─────────────────────────────────────────────
ON, KUY = 1.5, 7.
class Bolum:
    """bir bölümün iki izi (calgi: müzik zamanı, efekt: hikâye zamanı) ve yankı yolları"""
    def __init__(s, ad, t0, t1):
        s.ad, s.r = ad, np.random.default_rng(int(hashlib.md5(ad.encode()).hexdigest()[:8], 16)); s.bas = dict(calgi=m(t0)-ON, efekt=e(t0)-ON); s.n = dict(calgi=int((m(t1)-m(t0)+ON+KUY)*SR), efekt=int((e(t1)-e(t0)+ON+KUY)*SR)); s.yol = {}
    def rn(s): return np.random.default_rng(s.r.integers(1 << 31))
    def koy(s, iz, x, t, g=0., pan=0., yan=None, kuru=0.):
        """x'i t anına (izin kendi zamanı) koyar. yan: {'oda': dB, ...} yankıya giden; kuru: doğrudan sesin dB'i (None: yalnız yankı)"""
        x = np.asarray(x); i = int(round((t-s.bas[iz])*SR)); a = (np.clip(pan, -1, 1)+1)*np.pi/4; w = np.array((np.cos(a), np.sin(a)))*(1 if x.ndim == 1 else 1.4142)
        if i < 0: x = x[-i:]; i = 0
        k = min(len(x), s.n[iz]-i)
        if k <= 0: return
        y = ((x[:k, None] if x.ndim == 1 else x[:k])*(w*db(g))).astype(f32)
        for ad, d in [('kuru', kuru)]+list((yan or {}).items()):
            if d is None: continue
            if (iz, ad) not in s.yol: s.yol[(iz, ad)] = np.zeros((s.n[iz], 2), f32)
            s.yol[(iz, ad)][i:i+k] += y*f32(db(d))
    def bitir(s):
        o = {}
        for iz in ('calgi', 'efekt'):
            y = s.yol.get((iz, 'kuru'), np.zeros((s.n[iz], 2), f32)).copy()
            for (i2, ad), x in s.yol.items():
                if i2 == iz and ad != 'kuru':
                    h = mekan(ad).astype(f32); k = x.mean(1)*f32(1.4142*.6)
                    for c in (0, 1): y[:, c] += konv(k+x[:, c]*f32(.55), h[:, c], len(y))
            o[iz] = y
        return o
# ───────────────────────────────────────────── müzik dili ─────────────────────────────────────────────
class Harita:
    """sekizlik (u) -> saniye: çapalar arasında doğrusal, uçlarda aynı hızla sürer"""
    def __init__(s, *P): s.b, s.t = np.array([p[0] for p in P], float), np.array([p[1] for p in P], float)
    def __call__(s, b):
        b = np.asarray(b, float); y = np.interp(b, s.b, s.t); h0, h1 = (s.t[1]-s.t[0])/(s.b[1]-s.b[0]), (s.t[-1]-s.t[-2])/(s.b[-1]-s.b[-2]); return np.where(b < s.b[0], s.t[0]+(b-s.b[0])*h0, np.where(b > s.b[-1], s.t[-1]+(b-s.b[-1])*h1, y))
# cümleler (dördüncü oktav, çocukların kendi perdesi): A açık, K kapalı; B ve C yalnız altın masalda: aynı cümlenin dörtlü yukarısı ve inen orta yolu
_c = lambda s: [(b, d, nota(n)) for (b, d), n in zip(((0, 3), (3, 1), (4, 2), (6, 1), (7, 1), (8, 4), (12, 2)), s.split())]
CUMLE = dict(A=_c('F#4 E4 F#4 E4 C#4 E4 E4'), K=_c('F#4 E4 F#4 E4 C#4 D4 D4'), B=_c('B4 A4 B4 A4 F#4 A4 A4'), C=_c('G4 F#4 G4 F#4 D4 E4 E4'))
def ezgi(s, u0=0., u1=1e9, ok=0.):
    """'AKBC' cümle dizisi, her biri 16u -> [(u, uzunluk, nota)]; [u0,u1) arası"""
    return [(16*i+b, d, n+ok) for i, c in enumerate(s) for b, d, n in CUMLE[c] if u0-1e-9 <= 16*i+b < u1-1e-9]
def soz(L, H, son=None, bag=.0, kabart=1.6):
    """nota listesi + tempo -> (başlangıç, çalgı sözü): cümlenin yayı ve yükselen notalar biraz öne çıkar. bag: son notadan sonra uzama"""
    b0 = L[0][0]; bn = L[-1][0]+L[-1][1]; S_ = []; t = float(H(b0)); t0 = t
    for i, (b, d, n) in enumerate(L):
        x, y = float(H(b)), float(H(b+d))+(bag if i == len(L)-1 else 0); y = min(y, son) if son else y
        if x > t+.02: S_.append((None, x-t))
        if y-x < .04: break
        S_.append((n, y-x, kabart*np.sin(np.pi*np.clip((b-b0+.5)/(bn-b0), 0, 1))-kabart/2+.06*(n-L[0][2]), '')); t = y
    return t0, S_
def tel(B, t, n, g=-8., tur='lavta', pan=0., yan=None, sus=None, v=None, kuru=0.):
    """tek tel. g: dB (REF'e göre); sus: sn sonra parmakla susturulur"""
    n = nota(n); v = float(np.clip((g+26)/24, .12, .95)) if v is None else v; x = tel_ses(n, tur, float(np.clip(v+B.r.normal(0, .05), .1, 1)), int(B.r.integers(0, 3)))
    if sus is not None and sus < len(x)/SR-.1: k = int(sus*SR); f = int(.07*SR); x = x[:k+f].copy(); x[k:] *= kos(f)[::-1]
    B.koy('calgi', x, t+B.r.normal(0, .006), g+B.r.normal(0, .5), pan+B.r.normal(0, .02), yan or {'oda': -11}, kuru)
def bogul(B, t, n, g=-14., pan=0.):                      # parmağın altında ölen tel: perde yok, yalnız tık
    x = tel_ses(nota(n), 'lir', .4, 1)[:int(.09*SR)]*np.exp(-np.arange(int(.09*SR))/SR/.016); B.koy('calgi', x*db(REF-gur(x)), t, g, pan, {'oda': -12})
def tel_ezgi(B, L, H, g=-8., tur='lavta', pan=0., yan=None, son=None, sus=1.6, vurgu=1.):
    for i, (b, d, n) in enumerate(L):
        t = float(H(b))
        if son and t >= son-.02: break
        w = {0: 1., 4: .5, 8: .8}.get(b % 16, -.5 if d < 2 else 0); tel(B, t, n, g+vurgu*w+1.4*np.sin(np.pi*(i+.7)/len(L))-.7, tur, pan, yan, sus=None if sus is None else (float(H(b+d))-t)*sus+.15)
def yay_ezgi(B, L, H, g=-9., ses='tiz', pan=0., yan=None, son=None, kisi=2, bag=0., **p):
    """bir ezgi, kisi kadar viol ile ünison"""
    t0, S_ = soz(L, H, son, bag)
    for i in range(kisi): B.koy('calgi', yay(S_, ses, B.rn(), **p), t0+max(-.02, B.r.normal(.012, .012))-.03, g-10*np.log10(kisi)+B.r.normal(0, .5)+(1.5 if kisi > 1 else 0), pan+(0 if kisi == 1 else B.r.uniform(-.22, .22)), yan or {'oda': -10})
def kaval_ezgi(B, L, H, g=-9., pan=.1, yan=None, son=None, bag=0., **p): t0, S_ = soz(L, H, son, bag); B.koy('calgi', kaval(S_, B.rn(), **p), t0-.02, g, pan, yan or {'salon': -9})
SAZ = (-.45, .40, -.18, .30)
def konsort(B, bag, g=-10., kisi=2, yan=None, birak=1.2, atak=.30, parlak=.55, uc=7000, kabar=.25, vib=11, dip=.22, kis=(0, 0, 0, 0), **p):
    """dört sesli viol topluluğu. bag: [(müzik zamanı, 'B T A S')..., (bitiş, None)]; aynı kalan ses bağlanır"""
    T = [q[0] for q in bag]; C_ = [N(q[1]) for q in bag[:-1]]
    for v in range(len(C_[0])):
        S_ = []
        for i, c in enumerate(C_):
            d = T[i+1]-T[i]
            if S_ and S_[-1][0] == c[v]: S_[-1] = (c[v], S_[-1][1]+d, 0, '')
            else: S_.append((c[v], d, B.r.normal(0, .4), ''))
        o = np.mean([q[0] for q in S_]); ses = 'pes' if o < 53 else 'tenor' if o < 64 else 'tiz'
        for k in range(kisi): B.koy('calgi', yay(S_, ses, B.rn(), atak=atak, birak=birak, parlak=parlak, uc=uc, kabar=kabar, vib=vib, dip=dip, **p), T[0]+max(0, B.r.normal(.03, .03))-.05, g-4-10*np.log10(kisi)+kis[v], SAZ[v]+B.r.uniform(-.2, .2), yan or {'oda': -8})
def dem(B, L, t0, t1, g=-14., yan=None, **p):
    """uzun ses (dem)"""
    for n in N(L): q = dict(atak=.9, birak=1.4, parlak=.45, uc=5000, vib=5, kabar=.15, dip=.1); q.update(p); B.koy('calgi', yay([(n, max(.3, t1-t0))], 'pes' if n < 53 else 'tenor' if n < 64 else 'tiz', B.rn(), **q), t0, g, B.r.uniform(-.3, .3), yan or {'oda': -8})
def titre(B, L, t0, t1, g=-14., P=((0, .2), (1, 1)), hizi=12.5, yan=None, **p):
    """titrek yay: gerilim. P: (oran, şiddet)"""
    for n in N(L):
        q = dict(atak=.15, birak=.25, parlak=.7, uc=8000, vib=0, kabar=0., dip=0., hisir=.14); q.update(p); x = yay([(n, t1-t0)], 'pes' if n < 53 else 'tenor' if n < 64 else 'tiz', B.rn(), **q); k = len(x); u = np.arange(k)/SR; f = hizi*(1+.05*yavas(B.r, k, 2, SR))+B.r.uniform(-.8, .8); w = .42+.58*np.abs(np.sin(np.pi*np.cumsum(f)/SR)); B.koy('calgi', x*w*np.interp(u/(t1-t0), [a for a, _ in P], [b for _, b in P]), t0, g, B.r.uniform(-.5, .5), yan or {'oda': -9})
def vur(B, t, tur='dum', g=-10., pan=0., v=None, yan=None, iz='calgi'):
    v = v or float(np.clip((g+24)/22, .2, 1)); j = int(B.r.integers(0, 4)); q = round(v*5)/5; x = sakla(f'vur_{tur}_{int(q*10)}_{j}', lambda: bendir(tur, q, np.random.default_rng(j)) if tur in ('dum', 'tek') else davul(q, np.random.default_rng(j)) if tur == 'davul' else alkis(np.random.default_rng(j), 8), bendir, davul, alkis, (tur, q, j)); B.koy(iz, x, t+B.r.normal(0, .005), g+B.r.normal(0, .6), pan+B.r.normal(0, .04), yan or {'acik': -12})
def ceng(B, H, u0, u1, akor, g=-15., adim=.6667, desen=(0, 2, 4, 5, 3, 4, 6, 4, 3, 5, 4, 2), yan=None, seyrek=0., tur='altin', son=None, k=1.):
    """altın çeng: akor(u) -> pesten tize 7 nota; desen boyunca kırık akor. Akor değişince yeni akorda yeri olmayan tel elle susturulur. seyrek: atlanan nota payı"""
    U = np.arange(u0, u1-1e-6, adim); A_ = [akor(u) for u in U]; i = 0
    for i, u in enumerate(U):
        L = N(A_[i]); j = desen[i % len(desen)]; t = float(H(u))
        if son and t > son: break
        if (i % 6 == 0 or B.r.random() >= seyrek) and j < len(L):
            c = next((q for q in range(i+1, len(U)) if A_[q] != A_[i] and L[j] % 12 not in [x % 12 for x in N(A_[q])]), None); bit = float(H(U[c])) if c is not None else son; tel(B, t+B.r.normal(0, .007), L[j], g+(1.6 if i % 6 == 0 else 0)+k*1.5*np.sin(np.pi*(u-u0)/(u1-u0))+B.r.normal(0, .7), tur, -.55+1.1*j/6, yan or {'salon': -8}, sus=None if bit is None else max(.25, bit-t+.05))
def halo(B, L, t0, t1, g=-20., yan=None, n=5):
    """uzaktan, sözsüz 'u' (kadın sesleri): yalnız masalın büyüsü için, çok kısık"""
    d = t1-t0; x = soyle([(q, d, 0, 'u') for q in N(L)[:1]], 'kadin', n, B.rn(), zor=.05, vib=18, kapan=.5, egim=1.6, soluk=.05, akort=14); B.koy('calgi', uclar(x, min(1.2, d*.35), min(1.5, d*.4)), t0-SOYLE_ON, g, 0, yan or {'salon': -4}, -6)
def tozu(B, t, L='B5 D6 F#6 A6 C#7 E7', n=6, sure=.8, g=-24., iz='calgi'):
    """altın tozu: birkaç küçük çan"""
    L = N(L)
    for i in range(n): q = float(B.r.choice(L)); j = int(B.r.integers(0, 3)); x = sakla(f'cam_{int(q)}_{j}', lambda: cam(q, .35, np.random.default_rng(j), .9), cam, (q, j)); B.koy(iz, x, t+sure*(i+B.r.random()*.7)/n, g+B.r.uniform(-5, 1), B.r.uniform(-.8, .8), {'salon': -5})
# ───────────────────────────────────────────── efekt yerleştirme ─────────────────────────────────────────────
def ses(B, x, t, g=-10., pan=0., yan=None, kuru=0., iz='efekt'): B.koy(iz, x, t, g, pan, yan or {'acik': -12}, kuru)
def ef(B, ad, t, g=-10., pan=0., bas=0., son=None, gir=.01, cik=.15, us=0., alt=0., hiz=1., yan=None, kuru=0.):
    """hazır kayıttan kesit: bas..son (sn), tepe gürlüğü REF+g"""
    x = kayit(ad, us, alt); x = x[int(bas*SR):int((son or 1e4)*SR)]; x = hizla(x, hiz) if hiz != 1 else x; x = uclar(x, gir, cik); B.koy('efekt', x*db(REF-gur(x)), t, g, pan, yan or {'acik': -12}, kuru)
def zarfla(x, P): n = len(x); q = np.interp(np.arange(n)/SR, [p[0] for p in P], [p[1] for p in P]); return x*(q if x.ndim == 1 else q[:, None])
def yatak(B, x, P, g=-20., pan=0., yan=None, kuru=0.):
    """döngülü ortam sesi. P: [(hikâye zamanı, 0..1)...]"""
    t0, t1 = P[0][0], P[-1][0]; B.koy('efekt', zarfla(dongu(x, int((t1-t0)*SR), B.r), [(t-t0, v) for t, v in P]), t0, g, pan, yan or {}, kuru)
def dongule(x, k=.8):
    k = int(k*SR); w = np.sqrt(np.linspace(0, 1, k)); w = w if x.ndim == 1 else w[:, None]; y = x[:-k].copy(); y[:k] = y[:k]*w+x[-k:]*w[::-1]; return y
@functools.lru_cache(None)
def KAL(hal):
    """kalabalık döngüleri: üretilmiş kayıt varsa o + altında sentez uğultu (kısık kaydın tabanını örter), yoksa yalnız sentez"""
    ad, kz, sen = dict(soz=('kalabalik_1', 0., -7.), alay=('alay_1', 0., -9.), fisilti=('mirilti_1', 0., -4.), panik=('calkanti_1', 0., -6.)).get(hal, (None, 0, 0)); K_ = dict(soz=(10, 'soz', 34, 'eeekkkc', .62, 3), alay=(5, 'alay', 14, 'eeeeek', .4, 3), fisilti=(5, 'fisilti', 11, 'ekeke', .30, 3), panik=(4.5, 'panik', 18, 'ekkce', .5, 3), cosku=(8, 'cosku', 26, 'eekc', .5, 3))[hal]
    s = sakla(f'kal_{hal}', lambda: kalabalik(K_[0], K_[1], K_[2], K_[3], 1, K_[4], K_[5]), kalabalik, CL._konus, CL.mekan, repr(K_)).astype(float); f = f'{EFK}/{ad}.mp3'
    if not ad or not os.path.exists(f): return s
    x = oku(f, SR, 2); x = uclar(yuk(x, 110), .02, .02); x = x*db(REF-gur(x)); x = dongule(x, min(.8, len(x)/SR/5)); y = x+dongu(s, len(x))*db(sen); return y*db(REF-gur(y))
def su(us=.0): return dongule(kayit('deniz', us, 90.)*1., 1.2)
@functools.lru_cache(None)
def _cocuk():
    x = oku(f'{EFK}/cocuk_1.mp3', SR, 2); x = yuk(x, 150); X = sfft.rfft(x, axis=0); f = sfft.rfftfreq(len(x), 1/SR); X *= db(np.interp(f, [0, 300, 1000, 2200, 3500, 6000, 9000, 24000], [-1, 0, 0, 2.5, 4.5, 2, -4, -12]))[:, None]; x = sfft.irfft(X, len(x), axis=0); return x*db(REF-gur(x))
def cocuk(c, u0=0., u1=16., gir=.03, cik=.14, once=.24, son_c=None):
    """çocuk kaydından c. cümle (0..3), [u0,u1) sekizlikleri -> (ses, ilk vuruşa kadarki pay). u1=16: cümlenin doğal sonu (sonraki cümlenin 'l'si başlamadan). son_c: kesit bu cümlenin u1'inde biter (kayıttaki gibi kesintisiz)"""
    f = lambda c, u: float(np.interp(u, sorted(P_[c]), [P_[c][q] for q in sorted(P_[c])])); q = c if son_c is None else son_c; a = max(0., f(c, u0)-(once if u0 == 0 else .05)); b = f(q, u1) if u1 < 15.9 else P_[q][14]+.31; return uclar(_cocuk()[int(a*SR):int((b+cik*.5)*SR)], gir, cik), f(c, u0)-a
def cocuk_H(c, t): p = P_[c]; k = sorted(p); return Harita(*[(u, t+p[u]-p[0]) for u in (0, 4, 8, 12, 16)])          # o cümlenin vuruş haritası, ilk vuruş t'de
# ───────────────────────────────────────────── küçük nesneler ─────────────────────────────────────────────
def kazma(r, maden=.7, hz_=1.5):
    """taşa/duvara sert vuruş: kanalın kaya kaydından bir kırılma + istenirse maden çınlaması"""
    z = kayit('rock_crash', .25, 90.); s0 = r.choice((.045, .205, .375, .445)); y = hizla(z[int(s0*SR):int((s0+.30)*SR)], hz_*r.uniform(.9, 1.1)); y = uclar(y, .0005, .12); y = y/np.abs(y).max(); n = int(.9*SR); o = np.zeros(n); o[:len(y)] += y[:n]; t = np.arange(n)/SR; k = bant(r.standard_normal(n), 1500, 9000, n=1)*np.exp(-t/.004)
    q = sum(a*np.sin(2*np.pi*f*r.uniform(.97, 1.03)*t+r.uniform(0, 6))*np.exp(-t/u) for f, u, a in ((1870, .035, .6), (2710, .06, 1.), (4150, .045, .7), (5930, .03, .5))); o += maden*(q*.35+k/np.abs(k).max()*.8)*np.minimum(1, t/.0004)+.35*np.sin(2*np.pi*88*t)*np.exp(-t/.05); return o*db(REF-gur(o))
def tas_kop(r, boy=1.):
    """elle sökülen tuğla: taşın taşa sürtünmesi, 0,10. saniyede kopuş"""
    z = kayit('rock_crash', .3, 70.); s0 = r.choice((.045, .205, .375, .445)); y = hizla(z[int(s0*SR):int((s0+.34)*SR)], r.uniform(.95, 1.2)/boy); y = uclar(y, .001, .12); y = y/np.abs(y).max(); n = int(.95*SR); o = np.zeros(n); k = int(.10*SR); j = min(len(y), n-k); o[k:k+j] += y[:j]; q = k+int(.03*SR); u = np.arange(q)/SR
    s = bant(r.standard_normal(q), 500, 3600, n=1)*np.linspace(0, 1, q)**2*(.6+.4*np.sin(2*np.pi*37*u)); o[:q] += s/np.abs(s).max()*.35; t = np.arange(n-k)/SR; o[k:] += .5*np.sin(2*np.pi*70/boy*t)*np.exp(-t/.06); return o*db(REF-gur(o))
def camur(r):
    """ıslak toprağa düşüş: tok, vıcık, birkaç damla"""
    n = int(.9*SR); t = np.arange(n)/SR; a = alc(r.standard_normal(n), 700); w = bant(r.standard_normal(n), 350, 2400, n=1); x = np.sin(2*np.pi*(58*t+1.2*(1-np.exp(-t/.03))))*np.exp(-t/.09)+a/np.abs(a).max()*np.exp(-t/.05)+.55*w/np.abs(w).max()*np.exp(-np.maximum(0, t-.02)/.07)*np.clip((t-.008)/.01, 0, 1)*(.65+.35*np.sin(2*np.pi*31*t))
    for q in r.uniform(.12, .5, 7): i = int(q*SR); u = np.arange(int(.03*SR))/SR; x[i:i+len(u)] += r.uniform(.05, .16)*np.sin(2*np.pi*(r.uniform(700, 1600)*u+9000*u*u))*np.exp(-u/.007)
    return uclar(x, .001, .1)*db(REF-gur(x))
def damla(r, f0=1250.):
    """tek damla: yukarı kayan kısa kabarcık"""
    t = np.arange(int(.14*SR))/SR; x = np.sin(2*np.pi*np.cumsum(f0+f0*.72*(1-np.exp(-t/.012)))/SR)*np.exp(-t/.03)*np.minimum(1, t/.001); return x*db(REF-gur(x))
def lup(r):
    """küçük taş suya: boğuk kabarcık, iki küçük halka"""
    n = int(.8*SR); t = np.arange(n)/SR; w = bant(r.standard_normal(n), 700, 5000, n=1); x = .35*w/np.abs(w).max()*np.exp(-t/.02)
    for q, f, g in ((.018, 330., 1.), (.13, 520., .35), (.21, 610., .2)): i = int(q*SR); u = t[:n-i]; x[i:] += g*np.sin(2*np.pi*np.cumsum(f*(1+1.1*(1-np.exp(-u/.045))))/SR)*np.exp(-u/.05)*np.minimum(1, u/.002)
    return x*db(REF-gur(x))
def tirnak(sn, r):
    """dört tırnak minede: birlikte başlayan, takıla takıla giden ince çizikler"""
    n = int(sn*SR); t = np.arange(n)/SR; o = np.zeros(n)
    for j in range(4):
        f = 1700*2**(j*.23)*(1+.05*t/sn+.02*np.clip(yavas(r, n, 9, SR), -1, 1)); w = bant(r.standard_normal(n), 1300+350*j, 5000+600*j, n=1); tut = np.clip(.55+.7*np.clip(yavas(r, n, 34, SR), -1, 1), 0, 1)**2; o += (.16*np.sin(2*np.pi*np.cumsum(f)/SR)+.8*w/np.abs(w).max())*tut
    return uclar(o*np.interp(t/sn, [0, .03, .7, 1], [0, 1, .75, 0]), .004, .05)*db(REF-gur(o))
SEC = {}
def bolum(ad, bas, son):
    def d(f): SEC[ad] = (f, bas, son); return f
    return d
# ═══════════════════════════════════════════ BÖLÜMLER ═══════════════════════════════════════════
def hizlan(x, K, n=None):
    """değişken hızla okuma (perde ve süre birlikte kayar). K: [(sn, hız)...]; n örneğe tamamlanır"""
    n = n or int(K[-1][0]*SR); p = np.cumsum(np.interp(np.arange(n)/SR, [k[0] for k in K], [k[1] for k in K])); p = p[p < len(x)-2]; return np.pad(np.interp(p, np.arange(len(x)), x), (0, n-len(p)))
def yumru(x, k=3.5): y = np.tanh(k*x/np.abs(x).max()); return y*db(REF-gur(y))          # vuruşun sivri ucunu yuvarlar, gürlüğünü korur
def dolu(x, sn=.09, us=.7):                             # vuruş vuruş giden gıcırtının aralarını doldurur: tek sürtünme sesi
    k = int(sn*SR); return x/(np.sqrt(np.convolve(x**2, np.hanning(k)/k*2, 'same')+1e-7)**us)
def govde_sik(tohum=5, a=58., b=1900., kac=110, uz=.34, egik=.75):
    """atın gövdesi: içi boş, iri, her tahtası başka titreşen bir kutu. Kipler sık ve düzensizdir: perde duyulmaz"""
    def yap():
        r = np.random.default_rng(tohum); n = int(1.6*SR); t = np.arange(n)/SR; h = np.zeros(n)
        for f in a*(b/a)**(np.sort(r.random(kac))**.85): h += r.normal(0, 1)*(f/a)**-egik*np.sin(2*np.pi*f*t+r.uniform(0, 6.3))*np.exp(-t/(uz*(a/f)**.62*r.uniform(.5, 1.4)))
        return h/np.sqrt((h**2).sum())
    return sakla(f'govde_{tohum}', yap, (tohum, a, b, kac, uz, egik))
def at_inler(r, sn=2.8, hava=.75, k1=.42, k2=.63):
    """at inler: yük altında dönen iri kirişin uzun gıcırtısı (kapı kaydı, yarı hızdan yavaş, üç kat) + boş gövdeden geçen hava. İnsan ya da hayvan sesi yok"""
    n = int(sn*SR); t = np.arange(n)/SR; d = kayit('door', 1., 60.); P = [(0, .80), (.35, 1.15), (.9, 1.), (1.7, .80), (sn, .62)]; g = np.zeros(n)
    for j, (k, a, p0) in enumerate(((k1, 1., 1.10), (k2, .7, .95), (k1*.72, .6, 1.45))): q = hizlan(d[int(p0*SR):], [(x, k*y*(1+.04*j)) for x, y in P]); g += a*q/q.std()
    g = dolu(g); a = hizlan(kayit('ruzgar', 0., 60.)[int((3.8+r.uniform(0, 1.2))*SR):], [(x, 1.35*y) for x, y in P]); a = np.tanh(1.05*a/a.std()); o = g/g.std()+hava*a/a.std(); G = o*.35
    for f, b, k in ((142, 60, .9), (236, 80, 1.), (371, 110, 1.), (565, 160, .85), (860, 240, .6), (1320, 360, .4)): G = G+k*bant(o, f-b/2, f+b/2, n=1)
    G = G/G.std()*np.interp(t, [0, .06, .38, .95, 1.8, sn], [0, .55, 1, .72, .28, 0]); G = egim(yuk(G, 65), .45); return uclar(G, .02, .5)*db(REF-gur(G))
def tas_kir(r, hz_=3., sn=.30, alt=1200):
    """gerçek kırılma dokusu: kanalın kaya kaydındaki dökülme, küçücük parçalara hızlandırılmış; tepe 1"""
    z = kayit('rock_crash', .5, 60.); s0 = r.uniform(.05, 1.2); y = yuk(hizla(z[int(s0*SR):int((s0+sn*hz_)*SR)], hz_), alt, n=2); return y/np.abs(y).max()
def agir_yuk(sn, r):
    """atın içinden: ipe asılanların boğuk adımı, toprağı ezen tekerlek, yükü taşıyan kirişin inlemesi; sonda hız düşer"""
    n = int(sn*SR); t = np.arange(n)/SR; H_ = lambda k: [(0, k), (max(.1, sn-.35), k), (sn, .55*k)]; w = hizlan(kayit('rock_roll', .30, 45.)[int(1.3*SR):], H_(.58), n); w = alc(w, 1500, n=1)*(.8+.35*np.sin(2*np.pi*.85*t+1.)); g = dolu(sum(a*hizlan(kayit('door', .9, 60.)[int(p*SR):], H_(k), n) for k, p, a in ((.46, 1.02, 1.), (.31, .80, .9), (.64, 1.25, .45))), .06, .55); g = alc(g, 3200, n=1)
    a = kayit('adim', 0., 60.); a = alc(hizlan(a[int(1.28*SR):], H_(.92), n)+.8*hizlan(a[int(.02*SR):], H_(1.07), n), 620, n=2); o = w/w.std()+.95*g/g.std()+.45*a/a.std(); return uclar(o*np.interp(t, [0, sn-.12, sn], [1, 1, .55]), .006, .02)*db(REF-gur(o))
def uc_yuz(B, k):
    """üç yüz, üç düz kesme: kısa, kuru üç vuruş. mi, do#, boğuk tel"""
    [(tel(B, m(AN[f'{k}_yuz_{i+1}']), n, -8.5, 'lir', p, {'oda': -16}, sus=.30), ses(B, tahta(.25, B.rn(), .5, 1.1), AN[f'{k}_yuz_{i+1}']-.004, -21, p, {'oda': -16})) for i, (n, p) in enumerate((('E4', -.3), ('C#4', .0)))]; bogul(B, m(AN[f'{k}_yuz_3']), 'D4', -11, .3); ses(B, tahta(.25, B.rn(), .55, .9), AN[f'{k}_yuz_3']-.004, -21, .3, {'oda': -16})
@bolum('A', 0., 'B01')
def b_A(B):
    a = AN; r = B.r; K = {'karin': -7}
    # karanlık: tekerlek ve ip, at durunca bir tok, sonra mutlak sessizlik
    L_ = a['A_tekerlek_durur']; q = np.random.default_rng(7); K0 = {'karin': -14}; ses(B, agir_yuk(L_+.01, q), 0., -3., 0, {'karin': -10}); ses(B, tahta(.9, q, 2.1), L_-.03, -9., 0, K0)
    # aralıktan gün ışığına: içerisi susar, dışarının uğultusu açılır; at durunca o da kısılır
    t = a['A02_beyaza_dalis']; Y = {'acik': -10}; ses(B, esinti(.62, B.rn(), 300, 3200, .66), t-.42, -20, 0, {'karin': -7, 'acik': -10}); yatak(B, KAL('soz'), [(t-.06, 0), (t+.30, .8), (a['A03_durur'], .8), (a['A03_durur']+.25, .10), (a['A03_ip_gerilir'], .12), (a['A03_ip_gerilir']+.5, .8), (a['A04_yuz_1'], .6), (a['A04_yuz_3']+.3, .2), (e('A05'), 0)], -16, 0, Y, -3)
    # atın karnına dalış, aralanan kapak; sonra üç yüz: mi, do#, boğuk tel (B'deki üç ismin habercisi)
    ses(B, esinti(.54, B.rn(), 200, 1800, .5), a['A03_karna_dalis']-.12, -20, 0, {'karin': -6}); t = a['A03_kapak_aralanir']; ses(B, zarfla(kapi_gicir(.42, B.rn(), (.85, 1.1), (0, .02)), [(0, 0), (.08, 1), (.42, .2)]), t, -17, 0, {'karin': -5}); ses(B, tahta(.3, B.rn(), .55, 1.1), t+.98, -20, 0, {'karin': -4})
    uc_yuz(B, 'A04'); t = a['A05_ata_kesme']; vur(B, m(t), 'dum', -17, 0, .35, {'oda': -12})
    # "Sonra yeniden çektiler": ip gerilir, tekerlek kıpırdar
    t = a['A02_ip_gerilir']; ses(B, kapi_gicir(.62, B.rn(), (.8, 1.1), (0, .1)), t-.50, -12, .2, K); ses(B, zarfla(araba(1.35, B.rn(), .8), [(0, 0), (.10, 1), (.8, .7), (1.35, 0)]), t+.02, -12, -.1, {'karin': -8})
    # dört haberci: her demirde kamera bir adım geri; altındaki gövde de uzaklaşır
    for i in range(4):
        t = a[f'A03_demir_{i+1}']; u = i/3; ses(B, tahta(.9, B.rn(), 1.7+.5*u), t-.012, -9-5*u, 0, {'karin': -9-6*u, 'acik': -14+5*u}); vur(B, t-.008, 'davul', -13-3.5*u, 0, .7, {'acik': -9+4*u}, 'efekt')
    g = kapi_gicir(1.5, B.rn(), (.7, 1.), (.02, .2)); ses(B, zarfla(g, [(0, 0), (.2, 1), (1.0, .5), (1.5, 0)]), a['A03_demir_1']-.16, -19, .25, {'acik': -8})
    t = a['A03_ip_gerilir']; ses(B, kapi_gicir(.6, B.rn(), (.75, 1.), (0, .1)), t-.10, -17, .3); ses(B, zarfla(araba(1.6, B.rn(), .8), [(0, 0), (.15, 1), (.7, .8), (1.6, 0)]), t+.08, -16, 0, {'acik': -9})
    # "oradaydım": atın gözünün karanlığına inerken pes bir dem
    t0, t1 = m('A05@Biliyorum'), m('B01'); dem(B, 'B1 F#2', t0, t1+.3, -15, atak=1.6); dem(B, 'B2', t0+.6, t1+.2, -19, atak=1.6); x = bant(r.standard_normal(int(1.5*SR)), 140, 900, n=1); x = x/x.std()*np.interp(np.arange(len(x))/len(x), [0, .72, .86, 1], [0, 1, .25, 0])**1.6; ses(B, x*db(REF-gur(x)), a['A05_goz_bebegi']-1.22, -18, 0, {'salon': -8})
def citir(r, z, sik, F=(1100, 1900, 3100, 4700, 6800), tau=.0008):
    """kâğıdın, kumun, kuru otun sesi: rastgele anlarda binlerce minik kırılma, her birinin tınısı başka. z: örnek örnek yoğunluk (0..1)"""
    n = len(z); o = np.zeros(n)
    for f in F: k = (r.random(n) < sik/len(F)/SR*z)*r.exponential(1., n)**1.5*r.choice((-1, 1), n); u = np.arange(int(tau*7*SR))/SR; f = f*r.uniform(.85, 1.18); o += konv(k, np.exp(-u/(tau*r.uniform(.6, 1.6)))*np.sin(2*np.pi*f*u+r.uniform(0, 6.3)), n)*(1900/f)**.35
    return o
def kagit(r, sn=.52):
    """ağır paçavra kâğıdın çevrilişi: yaprak kalkarken lifler çıtırdar, havayı iter, sn'nin %72'sinde yumuşak bir tokla yatar"""
    n = int((sn+.30)*SR); t = np.arange(n)/SR; k = int(.72*sn*SR); T = k/SR; z = np.interp(t, [0, .05, .35*T, .7*T, T, T+.05, T+.28], [0, .35, .45, 1., .75, .30, 0])*np.clip(.55+.75*yavas(r, n, 11, SR), .04, 1.6)
    c = citir(r, np.clip(z, 0, 1)**1.3, 2600); w = bant(r.standard_normal(n), 700, 4200, n=1); w = w/w.std()*np.clip(.5+.6*yavas(r, n, 31, SR), .05, 2)*z; o = c/np.abs(c).max()+.085*w; q = kayit('wings', .35, 160.); q = hizla(q[int(.10*SR):int(1.05*SR)], .95/(T+.25))[:n]; o[:len(q)] += .22*q/np.abs(q).max()
    u = t[:n-k]; y = bant(r.standard_normal(n-k), 130, 900, n=1)*np.exp(-u/.020)*np.minimum(1, u/.0025); o[k:] += .5*y/np.abs(y).max(); return uclar(o, .004, .08)*db(REF-gur(o))
def tuy(sn, r):
    """tüy kalem: harf harf çizikler; aşağı çekiş bastırarak, yukarı çekiş hafif; uç kâğıdın lifine takılır"""
    n = int((sn+.1)*SR); o = np.zeros(n); T = 0.; i_ = 0
    while T < sn-.04:
        as_ = i_ % 2 == 0; h = min(float(np.exp(r.normal(np.log(.085 if as_ else .055), .42))), sn-T, .24); k = max(400, int(h*SR)); u = np.arange(k)/k; g = (1. if as_ else .42)*r.uniform(.5, 1.15); z = np.sin(np.pi*u**(.6 if as_ else 1.1))**.8*np.clip(.6+.7*yavas(r, k, 38, SR), .05, 1.5)
        c = citir(r, np.clip(z, 0, 1), 5200, (1700, 2600, 3700, 5200, 7000), .0005); w = bant(r.standard_normal(k), 1500, 5200, n=1); y = c/(c.std()+1e-9)*.8+w/w.std()*z*.55; i = int(T*SR); q = min(k, n-i); o[i:i+q] += (y*g)[:q]; T += h+(r.uniform(.004, .03) if r.random() < .7 else r.uniform(.07, .16)); i_ += 1
    return uclar(yuk(o, 500), .003, .04)*db(REF-gur(o))
def firin(sn, r):
    """fırın ağzı: körüğün bastığı nefes ve közün uğultusu yükselir, en yüksek yerinde kesilir"""
    n = int(sn*SR); t = np.arange(n)/n; q = kayit('wings', .25, 70.); q = np.interp(np.linspace(0, .56*SR, n), np.arange(len(q)), q); a = bant(r.standard_normal(n), 80, 380, n=1); b_ = bant(r.standard_normal(n), 380, 1500, n=1); w = 1+.35*np.clip(yavas(r, n, 9, SR), -1, 1); x = 1.7*q/np.abs(q).max()+(a/a.std()*.30+.16*b_/b_.std()*t)*w*t**1.6; return uclar(x, .03, .012)*db(REF-gur(x))
def tin(r, m_='F#5', son=1.4):
    """mine donar: tek, sıcak, camsı tın"""
    f = float(hz(nota(m_))); n = int(son*2.4*SR); t = np.arange(n)/SR; o = sum(g*np.sin(2*np.pi*f*k*t+r.uniform(0, 6.3))*np.exp(-t/(son*u)) for k, g, u in ((1, 1., .44), (1.0007, .22, .30), (2.378, .34, .19), (2.390, .10, .15), (3.564, .17, .10), (4.93, .07, .06), (7.1, .05, .03))); k = bant(r.standard_normal(n), 900, 4200, n=1)*np.exp(-t/.004); o = o*np.minimum(1, (t+1/SR)/.0022)+.12*k/np.abs(k).max(); return uclar(o, 0, .3)*db(REF-gur(o))
def uc_serit(B, k):
    """üç ad şeridi sırayla öne çıkar: ikisi çınlar (mi, do#), üçüncüsünü parıltı örter, sesi boğuktur"""
    for i, n in enumerate(('E6', 'C#6')): t = AN[f'{k}_serit_{i+1}']; tel(B, m(t), n, -12, 'altin', (.35, -.35)[i], {'salon': -6}); ses(B, tahta(.2, B.rn(), .42, 1.2), t-.004, -20, (.35, -.35)[i], {'oda': -14})
    t = AN[f'{k}_serit_3']; x = alc(tel_ses(nota('D5'), 'altin', .5, 1), 620, n=2); x = x[:int(.5*SR)]*np.exp(-np.arange(int(.5*SR))/SR/.13); B.koy('calgi', x*db(REF-gur(x)), m(t), -15, -.15, {'oda': -10}); ses(B, esinti(.30, B.rn(), 1500, 7000, .35), t-.08, -22, -.15, {'oda': -12})
@bolum('B', 'B01', 'C01')
def b_B(B):
    """lir tek başına; sayfada oda kurur. Fırında ezgi susar, mine donunca aynı ezgi renklenir: viol topluluğu açılır, cümlenin "mi"si TROIA'ya düşer. Vuruş baştan sona aynı (B01 -> mine 16 sekizlik, mine -> TROIA 8)"""
    a = AN; t0 = m('B01')-.08; t1, t2, t3 = m(a['B02_mine']), m(a['B03_truva']), m(a['B03_priamos']); H = Harita((0, t0), (16, t1), (24, t2)); O_ = {'oda': -9, 'salon': -17}; Y_ = {'oda': -21}; S_ = {'salon': -7}; L = ezgi('A'); sy = m(a['B02_sayfa'])-.06
    for q, y in (([q for q in L if H(q[0]) < sy], O_), ([q for q in L if H(q[0]) >= sy], Y_)): tel_ezgi(B, q, H, -6.5, 'lir', .05, y, sus=2.2 if y is O_ else 1.3)
    r = B.r = np.random.default_rng(5)
    for u, n, g in ((0, 'B2', -9), (0, 'F#3', -13), (4, 'D3', -14), (6, 'A2', -10), (6, 'E3', -14), (8, 'E2', -9), (8, 'B2', -13), (10, 'G3', -14), (12, 'A2', -10)): tel(B, float(H(u)), n, g, 'bas' if nota(n) < 48 else 'lavta', -.25, O_ if H(u) < sy else Y_, sus=None if H(u) < sy else 1.2)
    dem(B, 'B1 F#2', t0, sy, -20, birak=.25); dem(B, 'E2 B2', float(H(8))-.2, float(H(14)), -22, Y_, birak=.5)
    # sayfa: yakın ve kuru. "Vergilius yazdı": dize altınla dolar
    ses(B, kagit(B.rn()), a['B02_sayfa']-.37, -13.5, 0, {'oda': -20}); t, k = a['B02_dize'], a['B02_dize_biter']; ses(B, tuy(k-t, B.rn()), t, -19, 0, {'oda': -20}); [tel(B, m(t+(k-t)*q), n, -25, 'altin', -.35+.7*q, {'oda': -14}, sus=.5) for q, n in ((.12, 'A5'), (.42, 'B5'), (.70, 'E6'), (.96, 'F#6'))]; ses(B, esinti(.44, B.rn(), 220, 1700, .45), a['B02_yukari']-.04, -21, 0, {'oda': -14})
    # fırın: nefes yükselir, mine donar; müzik açılır
    t = a['B02_firin']; ses(B, firin(a['B02_mine']-t+.16, B.rn()), t-.16, -11, .1, {'oda': -13}); ses(B, tin(B.rn()), a['B02_mine'], -8.5, .05, {'salon': -7}); [tel(B, t1+i*.018, n, -8-.5*i, 'lir', -.2+.1*i, S_, sus=2.6) for i, n in enumerate(('D3', 'A3', 'D4', 'F#4'))]; tel(B, t1, 'D2', -8, 'bas', -.1, S_)
    konsort(B, [(t1-.02, 'D2 A2 F#3 A3'), (float(H(20)), 'B1 F#2 D3 B3'), (float(H(22)), 'A1 E2 C#3 A3'), (t2, 'A1 E2 A2 E3'), (m('B03@Truva$')+.15, None)], -9, 3, S_, atak=.07, parlak=.7, kabar=.4, birak=1.1); yay_ezgi(B, ezgi('A', 0, 9), Harita((0, t1), (8, t2)), -7, 'tiz', -.1, {'oda': -9, 'salon': -9}, vib=17, kabar=.4, parlak=.8, kisi=2, son=t2+1.1); tel_ezgi(B, ezgi('A', 0, 8), Harita((0, t1), (8, t2)), -10, 'lavta', .25, S_, sus=2.)
    # "üç isim": iki şerit mi ve do# der, üçüncüsünü parıltı örter
    uc_serit(B, 'B02')
    # TROIA ve PRIAMVS düz kesmeyle okunur; kamera üçüncüsünün karanlığından geçer: alçak bir nefes, boğulan tel
    [tel(B, t2+i*.02, n, g, tur, p, O_) for i, (n, g, tur, p) in enumerate((('A2', -9, 'bas', -.2), ('E3', -13, 'lavta', -.1), ('A3', -13, 'lavta', 0), ('E4', -5.5, 'lir', .05)))]
    [tel(B, t3+i*.02, n, g, tur, p, O_) for i, (n, g, tur, p) in enumerate((('F#2', -9, 'bas', -.2), ('C#3', -13, 'lavta', -.1), ('A3', -14, 'lavta', 0), ('C#4', -5.5, 'lir', .05)))]; dem(B, 'A1 E2', t2+.8, t3, -21); dem(B, 'F#1 C#2', t3-.2, m(a['B03_gizli_isim'])+.2, -20)
    t = a['B03_golge']; ses(B, esinti(.66, B.rn(), 75, 520, .42), t-.10, -14, .1, {'oda': -9}); bogul(B, m(a['B03_gizli_isim']), 'D4', -11, .1)
    t = a['B03_deniz']; yatak(B, su(), [(t-.10, 0), (t+.30, .7), (e('C01')+.5, 1), (e('C01$'), .6), (e('C02'), .4), (e('C02@Çoluk')+1, 0)], -9)
def bicak_centik(r, uzun=False):
    """kral bıçağın ucuyla taşa çentik atar: kısacık, tiz, kuru kazıma; çelik yalnız sürtünürken duyulur, çınlamaz (donmaların demiri değil)"""
    sn = .17 if uzun else .095; n = int((sn+.05)*SR); t = np.arange(n)/SR; z = hizla(kayit('tas', 0., 300.)[int(r.uniform(.3, 4.5)*SR):], 2.4)[:n]; w = bant(r.standard_normal(n), 2600, 8200, n=1); tut = .45+.55*np.clip(np.sin(2*np.pi*np.cumsum(np.interp(t, [0, sn], [170, 260]))/SR), 0, 1)**1.5; y = bant(z, 1500, 6500, n=1); y = y/y.std()+.8*w/w.std()*tut; return uclar(y*np.interp(t, [0, .004, sn*.7, sn, sn+.05], [0, 1, .8, .25, 0]), .0005, .02)*db(REF-gur(y))
@bolum('C', 'C01', 'D01')
def b_C(B):
    a = AN; r = B.r
    # boş deniz, sabah: kaval A cümlesini açıkta bırakır; surda on çentik
    H = Harita((0, m('C01')+.12), (16, m('C01$')-.12)); kaval_ezgi(B, ezgi('A', ok=12), H, -8.5, .15, {'acik': -9, 'salon': -13}); dem(B, 'D3 A3', m('C01')-.4, m('C02')+.3, -19); [tel(B, float(H(u))+i*.04, n, -14, 'lavta', -.2) for u, L in ((0, 'D3 A3 D4'), (8, 'E3 B3'), (12, 'A2 E3')) for i, n in enumerate(L.split())]
    for i in range(10): t = a[f'C01_centik_{i+1}']; ses(B, bicak_centik(B.rn(), i in (4, 9)), t-.01, -15.5+.3*i+(2.5 if i in (4, 9) else 0), .3, {'acik': -13}); tel(B, m(t), 'B5', -21+(3 if i in (4, 9) else 0), 'altin', .3, sus=.03)
    # altın filoya dalış; sabah gemiler yaprak yaldız gibi silinir
    ses(B, esinti(.85, B.rn(), 180, 2100, .58), a['C01_dalis']-.40, -17, 0, {'acik': -8}); tozu(B, m(a['C01_dalis'])+.15, n=4, sure=.9, g=-25); ses(B, yaldiz_pul(1.0, B.rn(), 12., ((0, .5), (.4, 1), (1, .05))), a['C01_gemiler_silinir'], -18, .15, {'acik': -9})
    # kapılar, dökülen şehir, oyun havası: ezgi çocukların kendi hızında
    # parmaklık iki kez silkinir, sonra fırlar, yukarıda tok diye durur
    [(ses(B, tahta(.5, B.rn(), q), a[k], g, .1), ef(B, 'parmaklik', a[k]-.02, g-2, .1, b, b+.30, .003, .12, yan={'acik': -7})) for k, q, g, b in (('C02_parmaklik', 1.1, -13, 0.), ('C02_parmaklik_2', 1.3, -11, .30))]; t = a['C02_parmaklik_tepe']; ef(B, 'parmaklik', t-.34, -9, .1, 1.5, 3., .02, .25, hiz=1.6, yan={'acik': -7}); ses(B, tahta(.9, B.rn(), 2.1), t-.01, -8, 0, {'acik': -7}); ses(B, kapi_gicir(.6, B.rn(), (.65, .95), (0, .05)), a['C02_parmaklik'], -14, -.2, {'acik': -8}); ses(B, tahta(.4, B.rn(), .6, 1.1), a['C03_migfer'], -15, .1)
    ef(B, 'adim', a['C02_cocuk_kosar'], -17, .25, .05, 4.1, .2, .5, us=.3, hiz=2.05, yan={'acik': -8})          # kampa koşan çocuklar
    k = KAL('soz'); yatak(B, k, [(a['C02_kalabalik']-.5, 0), (e('C02$'), 1), (e('C03'), .8), (e('C03$'), .85), (a['C04_golge'], .9), (a['C04_golge']+.5, .10), (e('C04$'), .10), (e('C05'), .4), (e('C05$'), .6), (e('C06')+.4, .28), (e('C06$')-.6, .10), (a['C06_icerde_fisilti']+.1, 0)], -8, 0, {'acik': -12})
    H = Harita((0, m(a['C02_kalabalik'])), (48, m(a['C04_dans_durur']))); son = m(a['C04_dans_durur'])-.02; L = ezgi('AKA')
    def ak(u): c, v = int(u//16), u % 16; return ('D3 A3 D4 F#4' if v < 6 else 'A2 E3 A3 C#4' if v < 8 else 'G2 D3 G3 B3' if c == 1 and v < 12 else 'F#2 D3 A3 D4' if c == 1 else 'E3 B3 E4 G4' if v < 12 else 'A2 E3 A3 C#4')
    tel_ezgi(B, L, H, -8, 'lavta', -.25, son=son, sus=1.1); kaval_ezgi(B, [q for q in L if q[0] >= 16], H, -10, .3, {'acik': -8}, son=son); [kaval_ezgi(B, [(b, d, n+12) for b, d, n in L if b >= 32], H, -13, .4, {'acik': -8}, son=son)]
    for u in np.arange(0, 48):
        t = float(H(u))
        if t > son-.05: break
        v = u % 16
        if v in (0, 6, 8, 12): [tel(B, t+i*.012, n, -13.5-(0 if v in (0, 8) else 1.5), 'lavta', -.4+.1*i, sus=.45) for i, n in enumerate(ak(u).split())]
        if v in (0, 4, 8, 12): vur(B, t, 'dum', -12.5 if v in (0, 8) else -16, -.1)
        if v in (2, 6, 7, 10, 14, 15): vur(B, t, 'tek', -18.5+(1.5 if v in (6, 14) else 0), .15)
    dem(B, 'D3 A3', m(a['C02_kalabalik']), son, -18, birak=.15)
    for q, L_ in (('C03_cadir', 'A4 E5 B5'), ('C03_gemiler', 'F#4 D5 A5')): t = m(a[q]); [tel(B, t+i*(.05 if q == 'C03_cadir' else .20), n, -14, 'altin', .2*i, {'salon': -7}) for i, n in enumerate(L_.split())]; tozu(B, t+.1, n=4, sure=.6, g=-25)
    # at: dans durur. pesten göğe kat kat açılan beşli
    q = a['C04_toynak']; ses(B, tahta(1., B.rn(), 2.8), q, -8, 0, {'karin': -7, 'acik': -8}); vur(B, m(q), 'davul', -10, 0, .8, {'salon': -8}); [ses(B, tahta(.7, B.rn(), 1.15), a[k], g, -.1, {'karin': -3, 'acik': -10}) for k, g in (('C04_tok_1', -9), ('C04_tok_2', -7.5))]; ses(B, mine_kirik(B.rn(), 1.1, 0.), a['C04_tok_1']+.03, -14, -.1, {'karin': -10}); ses(B, mine_kirik(B.rn(), .95), a['C04_mine_duser'], -14.5, -.15, {'acik': -14})          # sopayla iki kez: içi boş; beyaz mine kabuğu kopar, kuma düşer
    t = m(a['C04_at']); s1 = m('C05')-.35; p = dict(kabar=.5, birak=1.1, parlak=.6)
    for n, q, g in (('D2', m('C04')+.1, -12), ('A2', m('C04')+.1, -13), ('E3', t, -13), ('A3', t+.25, -13.5), ('D4', m('C04@Tahtadan'), -13.5), ('E4', m('C04@Tahtadan')+.2, -14), ('A4', m(a['C04_dag']), -13), ('E5', m(a['C04_bas']), -13.5)): dem(B, n, q, s1, g, {'salon': -7}, **p)
    ses(B, kapi_gicir(2.2, B.rn(), (.42, .6), (0, .3)), e('C04@duruyordu')+.1, -17, 0, {'karin': -6, 'acik': -10}); vur(B, m(a['C04_dag']), 'davul', -13, 0, .6, {'salon': -7})
    # tartışma: iki lavta atışır, her öneri bir an ses olur
    H = Harita((0, m('C05')), (32, m('C05$')+.1)); D_ = ('F#3 E3 F#3', 'A3 G3 A3', 'E3 D3 E3', 'B3 A3 F#3', 'F#3 E3 C#3', 'G3 F#3 E3', 'F#3 E3 F#3', 'C#4 B3 A#3')
    for i, q in enumerate(D_): [tel(B, float(H(4*i+j*.62)), n, -12, 'lavta', (-.55, .55)[i % 2], sus=.22) for j, n in enumerate(q.split())]
    for i, n in enumerate(('B2', 'F#2', 'B2', 'G2', 'E2', 'F#2', 'B2', 'F#2')): tel(B, float(H(4*i)), n, -11.5, 'bas', 0, sus=.7); vur(B, float(H(4*i+2)), 'tek', -21, .1)
    dem(B, 'B2 F#3', m('C05'), m('C05$'), -20.5)
    t = a['C05_kapi']; ses(B, kapi_gicir(.7, B.rn(), (.6, .8), (0, .1)), t, -13, -.3); ses(B, tahta(.8, B.rn(), 1.7), t+.62, -13, -.3)
    t = a['C05_dagilir']; ses(B, esinti(.40, B.rn(), 700, 5200, .35), t-.12, -15, .3); tozu(B, m(t)+.05, n=4, sure=.5, g=-24); t = a['C05_dalga']; ef(B, 'deniz', t-.62, -11, .3, 6.7, 9.6, .3, .8, .2, hiz=2.); ef(B, 'water', t-.19, -9, -.3, .1, 1.7, .02, .5, hiz=1.6, yan={'acik': -8}); vur(B, m(t), 'davul', -13, -.1, .7)
    ef(B, 'mesale', a['C05_alev']-.02, -11, -.1, 0, 1.6, .005, .7); [ses(B, gicirti(.36, ((0, 24), (.5, 46), (1, 30)), B.rn(), 1.1, .16), a['C05_burgu']+i*(a['C05_burgu_durur']-.36-a['C05_burgu'])/3, -13.5, .15, {'karin': -8}) for i in range(4)]
    ses(B, zarfla(kapi_gicir(.55, B.rn(), (.8, 1.05), (0, .03)), [(0, 0), (.1, 1), (.55, .2)]), a['C06_aralanir'], -17, 0, {'karin': -6}); ses(B, tahta(.35, B.rn(), .7), a['C06_kapanir']+.10, -15, 0, {'karin': -4}); ses(B, esinti(.42, B.rn(), 300, 2600, .42), a['C06_kacis']-.02, -18)
    # "içine bakmak": iki nota, üçüncüsü yok; karanlıkta biri nefes alır
    dem(B, 'B1 F#2', m('C06')-.2, m('C06$')+1.2, -18); O_ = {'oda': -8}; tel(B, m('C06@akıllarına'), 'E4', -7, 'lir', 0, O_); tel(B, m('C06@akıllarına')+.02, 'A2', -12, 'bas', -.2, O_); tel(B, m('C06@geldi')+.12, 'C#4', -7, 'lir', 0, O_); tel(B, m('C06@geldi')+.14, 'F#2', -11, 'bas', -.2, O_)
    x = alc(kayit('mirilti_1', 0., 110.)[int(.8*SR):int(2.3*SR)], 1300, n=1); ses(B, zarfla(x*db(REF-gur(x)), [(0, 0), (.55, .8), (.8, 1), (1.45, 0)]), a['C06_icerde_fisilti']-.45, -17.5, .1, {'karin': -3}, -5)          # tahtanın ardında biri bir şey fısıldar, susar
def cizik(sn, r):
    """kömür kalemin tek çizgisi"""
    n = int(sn*SR); u = np.arange(n)/n; x = bant(r.standard_normal(n), 1300, 6000, n=1)*np.sin(np.pi*u)**.5*(.55+.45*np.clip(yavas(r, n, 45, SR), -1, 1)); return x*db(REF-gur(x))
def surunme(sn, r, kalin=1., islak=.4):
    """ağır, ıslak gövdenin taş üstünde kayışı: taş sürtme kaydı yarı hızda, boğuk; tek uzun hareket. Çatırtı ve kırbaç yok"""
    n = int(sn*SR); t = np.arange(n)/SR; a = alc(hizlan(kayit('tas', .1, 60.)[int(r.uniform(.2, 1.4)*SR):], [(0, .46/kalin), (sn*.5, .66/kalin), (sn, .48/kalin)], n), 2200, n=2); a = dolu(a, .12, .6); w = hizlan(kayit('water', .2, 300.)[int(1.3*SR):], [(0, .7), (sn, .9)], n); o = a/a.std()+islak*w/w.std(); return o*np.interp(t/sn, [0, .30, .65, 1], [0, 1, .85, 0])**1.2*db(REF-gur(o))
def fisilti_izi(sn, r):
    """bir ağızdan tek nefeslik fısıltı: kaydın ters çevrilmiş parçası, sözcük seçilmez"""
    z = kayit('mirilti_1', 0., 350.); k = int(sn*SR); L = [z[i:i+k][::-1] for i in r.integers(int(.2*SR), len(z)-k-int(.3*SR), 5)]; y = max(L, key=lambda q: (q**2).mean()); return uclar(y, .05, min(.2, sn*.35))*db(REF-gur(y))
def soluk(r):
    """kapanan ağız: kısacık iç çekiş"""
    n = int(r.uniform(.11, .16)*SR); u = np.arange(n)/n; x = alc(bant(r.standard_normal(n), 900, 3600, n=1)+.35*bant(r.standard_normal(n), 2400, 5200, n=1), 5000)*np.sin(np.pi*u**.7)**1.5; return x*db(REF-gur(x))
def su_kabarir(sn, r, tepe=.8):
    """deniz bir yerinden yükselir: dalga kaydının kendi kabarışı üçte iki hızda, altında ağır su kütlesi; tepe: en yüksek yeri (oran)"""
    n = int(sn*SR); t = np.arange(n)/SR; a = hizlan(kayit('deniz', .15, 45.)[int(5.55*SR):], [(0, .50), (sn*tepe, .66), (sn, .80)], n); b = alc(hizlan(kayit('rock_roll', 0., 35.)[int(.6*SR):], [(0, .33), (sn, .48)], n), 420, n=2); c = hizlan(kayit('water', .2, 250.)[int(2.2*SR):], [(0, .62), (sn, .8)], n)
    z = np.interp(t, [0, sn*.35, sn*tepe, sn], [0, .22, 1, 0])**1.3; o = a/a.std()*z+.6*b/b.std()*z**1.5+.35*c/c.std()*np.interp(t, [0, sn*.3, sn*tepe, sn], [0, .6, 1, 0]); return o*db(REF-gur(o))
def su_yarar(r, sn=2.4, hiz_=.78):
    """iri gövde suyu yarıp çıkar: su kaydının çarpışı ağırlaştırılmış, üstünden sular süzülür"""
    n = int(sn*SR); t = np.arange(n)/SR; a = hizlan(kayit('water', .25, 60.)[int(.06*SR):], [(0, hiz_*.8), (.5, hiz_), (sn, hiz_*1.1)], n); b = hizlan(kayit('deniz', .2, 60.)[int(6.15*SR):], [(0, .9), (sn, .7)], n); o = a/np.abs(a).max()*np.interp(t, [0, .05, .35, 1.1, sn], [0, .8, 1, .55, 0])+.5*b/np.abs(b).max()*np.interp(t, [0, .12, .6, sn], [0, 1, .6, 0]); return uclar(o, .01, .4)*db(REF-gur(o))
def tisla(sn, r, boy=1.):
    """iri yılanın soluğu: gırtlaktan gelen kalın hava, ağzın açılışıyla incelip kapanan tıslama; pürüzü düzensiz"""
    n = int(sn*SR); u = np.arange(n)/n; W = r.standard_normal(n); f = np.interp(u, [0, .22, .6, 1], [2300, 4600, 3900, 2500])/boy; k = 512; o = np.zeros(n+k); w = np.hanning(k); q = np.log2(np.fft.rfftfreq(k, 1/SR)+1)
    for c in range(0, n-k, k//2): F = np.log2(f[c+k//2]*(1+.10*r.normal())); h = np.exp(-.5*((q-F)/.38)**2)+.55*np.exp(-.5*((q-F-.93)/.30)**2)+.20*np.exp(-.5*((q-np.log2(620/boy))/.55)**2); o[c:c+k] += np.fft.irfft(np.fft.rfft(W[c:c+k]*w)*h)
    o = o[:n]*np.interp(u, [0, .10, .30, .62, 1], [0, .55, 1, .7, 0])**1.2*np.clip(1+.55*yavas(r, n, 33, SR)+.35*yavas(r, n, 9, SR), .1, 2.); g = bant(r.standard_normal(n), 110, 420, n=1)*np.interp(u, [0, .2, .7, 1], [0, 1, .5, 0])**1.5; o = o/o.std()+.55*g/g.std(); return uclar(o, .02, .15)*db(REF-gur(o))
def top_sek(r):
    """içi dolu deri top toprağa düşer: yumuşak, tok, kısa"""
    n = int(.22*SR); t = np.arange(n)/SR; f = 165*r.uniform(.94, 1.06); w = bant(r.standard_normal(n), 220, 1100, n=1); o = np.sin(2*np.pi*f*(t+.010*(1-np.exp(-t/.012))))*np.exp(-t/.028)+.7*w/np.abs(w).max()*np.exp(-t/.016); return uclar(o*np.minimum(1, t/.0012), .0005, .04)*db(REF-gur(o))
def top_yuvarlanir(sn, r):
    """deri topun taşta yavaşlayarak yuvarlanışı: her dönüşte dikişi değer"""
    n = int(sn*SR); t = np.arange(n)/SR; w = bant(r.standard_normal(n), 130, 900, n=1); f = np.interp(t, [0, sn], [5.2, 1.4]); d_ = .35+.65*np.clip(np.sin(2*np.pi*np.cumsum(f)/SR), 0, 1)**3; o = w/w.std()*d_*np.interp(t, [0, .06, sn*.5, sn], [0, 1, .6, 0]); return o*db(REF-gur(o))
def yaprak(r, sn=.34):
    """çelenk: kısa yaprak hışırtısı"""
    z = kayit('saz', .6, 500.); k = int(sn*1.5*SR); i = int(r.integers(int(.5*SR), len(z)-k-SR)); y = hizla(z[i:i+k], 1.5); t = np.arange(len(y))/SR; y = y*np.minimum(1, t/.02)*np.exp(-np.maximum(0, t-.06)/(sn*.35)); return uclar(y, .002, .05)*db(REF-gur(y))
def boru_titresim(r):
    """demirin halkası borazanlara değince madenin kendi kendine inlemesi (re)"""
    t = np.arange(int(.9*SR))/SR; x = sum(g*np.sin(2*np.pi*293.66*k*t+r.uniform(0, 6))*np.exp(-t/u) for k, g, u in ((1, 1., .30), (2, .7, .24), (3, .45, .18), (4, .25, .12), (5, .12, .08)))*np.minimum(1, t/.035)*(1+.25*np.sin(2*np.pi*11*t)); return x*db(REF-gur(x))
def bez_vur(r):
    """asılı bezin inip çarpması: yumuşak tok, kumaş hışırtısı"""
    n = int(.4*SR); t = np.arange(n)/SR; w, h = bant(r.standard_normal(n), 180, 1500, n=1), bant(r.standard_normal(n), 1500, 6000, n=1); x = w/np.abs(w).max()*np.exp(-t/.05)+.30*h/np.abs(h).max()*np.exp(-t/.09)+.8*np.sin(2*np.pi*95*t)*np.exp(-t/.04); return uclar(x*np.minimum(1, t/.004), .001, .1)*db(REF-gur(x))
def yelken_acilir(r):
    """ağır yelken bir silkinişte açılır: bez rüzgârı tutar, iki kez vurur, gerilir"""
    n = int(1.9*SR); t = np.arange(n)/SR; w = hizlan(kayit('wings', .3, 60.), [(0, .85), (1.9, .55)], n); o = 1.1*w/np.abs(w).max(); z = kayit('ruzgar', .4, 90.); i = int(r.integers(0, len(z)-n)); o += .30*z[i:i+n]/np.abs(z[i:i+n]).max()*np.interp(t, [0, .5, 1.2, 1.9], [0, 1, .7, 0])
    for q, g in ((.52, 1.), (.83, .5), (1.05, .25)): k = int(q*SR); u = t[:n-k]; b = bant(r.standard_normal(n-k), 90, 700, n=1); h = bant(r.standard_normal(n-k), 900, 4200, n=1); o[k:] += g*(b/np.abs(b).max()*np.exp(-u/.060)+.45*h/np.abs(h).max()*np.exp(-u/.035))*np.minimum(1, u/.006)
    return uclar(o, .02, .3)*db(REF-gur(o))
def savrulan_bez(sn, r, hiz_=4.6, ruz=1.):
    """rüzgâra tutulan bez: tek esinti, içinde dalga dalga çırpınma"""
    n = int(sn*SR); t = np.arange(n)/SR; z = kayit('ruzgar', .4, 90.); i = int(r.integers(0, len(z)-n)); w = z[i:i+n]; h = bant(r.standard_normal(n), 400, 4500, n=1); x = ruz*w/np.sqrt((w**2).mean())+1.1*h/np.sqrt((h**2).mean())*np.abs(np.sin(np.pi*hiz_*t))**5; return x*np.interp(t/sn, [0, .14, .72, 1], [0, 1, 1, .1])*db(REF-gur(x))
def bogukla(B, t0, t1, fc=430., gir=.10, cik=.20, g=1.5):
    """kulağını kapatan çocuğun duyduğu: t0..t1 (hikâye) arasında o ana kadar yerleştirilmiş her ses boğuklaşır, t1'de açılır"""
    for (iz, ad), y in B.yol.items():
        z = m if iz == 'calgi' else e; k = lambda t: int((z(t)-B.bas[iz])*SR); p = int(.35*SR); i, j = k(t0)-p, min(len(y), k(t1)+p); q = y[i:j].astype(np.float64); s = alc(q, fc, n=3); w = np.interp(np.arange(len(q))/SR-p/SR, [-.02, gir, z(t1)-z(t0)-.04, z(t1)-z(t0)+cik], [0, 1, 1, 0])[:, None]; y[i:j] = (q*(1-w)+s*w*db(g)).astype(f32)
@functools.lru_cache(None)
def odun(ad):
    """gerçek tahta kaydı ("100 CC0 metal and wood SFX", rubberduck, OpenGameArt, CC0); vuruş baştan 2 ms sonra, tepe 1"""
    x = oku(f'{VERI}/dis/oga/tahta_metal/{ad}.ogg'); i = int(np.argmax(np.abs(x) > .2*np.abs(x).max())); x = x[max(0, i-int(.002*SR)):]; return x/np.abs(x).max()
def topla(n, L):                                        # L: (ses, kazanç, sn): üst üste koyar
    o = np.zeros(n)
    for x, g, q in L: i = int(q*SR); k = min(len(x), n-i); o[i:i+k] += g*x[:k]
    return o
def mizrak_saplan(r, firla=.33):
    """mızrak: havayı yaran ağır sap, ısırılan ve damarı boyunca yarılan kalın tahta, boş karnın kısa cevabı, saplı çubuğun titremesi. Vuruş 'firla' saniyesinde; tahta sesleri gerçek kayıt"""
    n = int(2.2*SR); o = np.zeros(n); i0 = int(firla*SR); m_ = n-i0; t = np.arange(m_)/SR; w = hizlan(kayit('wings', .45, 160.)[int(.02*SR):], [(0, 1.), (max(.05, firla-.05), 1.9), (firla+.02, 2.2)], i0+int(.012*SR)); w = w*np.interp(np.arange(len(w))/SR, [0, firla*.5, firla-.03, firla+.012], [0, .35, 1, 0])**1.5; o[:len(w)] += .34*w/np.abs(w).max()
    v = topla(m_, ((hizla(odun('wood_breaking_01'), .84), 1., 0.), (hizla(odun('wood_slam_02'), .60), .9, .004))); h = govde_sik(); g = konv(v, h*np.exp(-np.arange(len(h))/SR/.13), m_); y = v+.6*g/np.abs(g).max()*np.abs(v).max()+topla(m_, ((hizla(odun('wood_cracking_03'), .85), .42, .085), (hizla(odun('wood_cracking_01'), .8), .26, .21), (hizla(odun('wood_cracking_02'), .9), .15, .40)))
    sal = np.abs(np.cos(np.pi*17.*t*(1+.03*np.exp(-t/.2))))**1.5; q = bant(konv(r.standard_normal(m_)*np.exp(-t/.16)*sal, govde_sik(9, 130., 900., 40, .05), m_), 180, 1200, n=1); y += .12*q/np.abs(q).max()*np.clip((t-.03)/.03, 0, 1)*np.exp(-t/.26)
    o[i0:] += y/np.abs(y).max(); o = np.tanh(1.8*o/np.abs(o).max()); return uclar(yuk(o, 50), .004, .25)*db(REF-gur(o))
def kapi_patlar(r):
    """ağır ahşap kapı içeriden savrulup taşa çarpar, bir kez seker (gerçek kayıtlar)"""
    return yumru(uclar(topla(int(1.3*SR), ((hizla(odun('wood_slam_04'), .78), 1., 0.), (hizla(odun('wood_slam_03'), .70), .8, .012), (hizla(odun('wood_breaking_01'), .95), .35, .004), (hizla(odun('wood_slam_01'), .85), .35, .17), (hizla(odun('wood_hit_02'), .8), .2, .31))), .001, .1), 1.6)
def cim_adim(r, k=0):
    """çim ve toprak üstünde koşan ayak: tok basış, ezilen ot"""
    s0 = (.115, .775, 1.365, 2.625, 3.325, 3.915, 4.585)[k % 7]; x = hizla(kayit('adim', .2, 70.)[int(s0*SR):int((s0+.30)*SR)], r.uniform(1.05, 1.2)); x = alc(uclar(x, .001, .12), 4200, n=1); y = yaprak(r, .22); return yumru(topla(int(.36*SR), ((x/np.abs(x).max(), 1., 0.), (y/np.abs(y).max(), .30, .004))), 2.)
def alev_kukrer(sn, r):
    """kapalı karnın içinde bir anda tutuşan alev: parlayış, dalga dalga uğultu, seyrek çıtırtı; sonunda bıçak gibi kesilir"""
    n = int(sn*SR); t = np.arange(n)/SR; p = kayit('wings', .25, 70.); p = np.interp(np.linspace(.30*SR, 1.0*SR, min(n, int(.55*SR))), np.arange(len(p)), p); q = dongu(kayit('ates_yakin', 0., 900.), n, r); f = np.clip(1+.55*yavas(r, n, 7, SR)+.45*yavas(r, n, 17, SR), .12, 2.4); bir = lambda x: x/x.std()
    w = bir(bant(r.standard_normal(n), 80, 700, n=1))+.42*bir(bant(r.standard_normal(n), 700, 3000, n=1))*np.clip(1+.8*yavas(r, n, 29, SR), .1, 2.4); o = (.9*w*f+.2*bir(q))*np.interp(t, [0, .07, .25, sn], [0, .75, 1, .9]); o[:len(p)] += 5.*p/np.abs(p).max(); return uclar(alc(o, 4200, n=1), .008, .008)*db(REF-gur(o))
def nefes_guc(r):
    """atıştan önceki efor soluğu: kısa, göğüsten"""
    n = int(.26*SR); u = np.arange(n)/n; x = bant(r.standard_normal(n), 420, 1700, n=1)+.35*bant(r.standard_normal(n), 1700, 3600, n=1); return x*np.sin(np.pi*u**.45)**1.4*db(REF-gur(x))
def bagiris(r):
    """uzakta kopan bağırış: kaydın kendi doğuşu ve kendi sönüşü (ortası kısaltılır), kumsalın havasından geçmiş"""
    x = kayit('battle', 0., 180.); a, b = hizla(x[:int(.60*SR)], .93), hizla(x[int(2.30*SR):int(4.9*SR)], .93); k = int(.16*SR); w = kos(k); y = np.concatenate([a[:-k], a[-k:]*w[::-1]+b[:k]*w, b[k:]]); return alc(uclar(y, .05, .5), 3600, n=1)
def esinti(sn, r, a=250, b=2600, tepe=.55):
    """kısa hava: savrulan bakış"""
    n = int(sn*SR); x = np.stack([bant(r.standard_normal(n), a, b, n=1) for _ in 'ab'], 1); x = x*(np.interp(np.arange(n)/n, [0, tepe, tepe+.12, 1], [0, 1, .8, 0])**1.8)[:, None]; return x*db(REF-gur(x))
@bolum('D', 'D01', 'E01')
def b_D(B):
    a = AN; r = B.r
    # koşan rahip: ezgi pes viollerde, iki kat hızlı
    H = Harita((0, m('D01')-.05), (32, m('D02')-.12)); son = m('D02')-.10; L = ezgi('AK', ok=-12)
    for ses_, g, ok in (('pes', -9.5, 0), ('tenor', -13, 12)): t0, S_ = soz([(b, d, n+ok) for b, d, n in L], H, son); S_ = [(q[0], q[1], (q[2] if len(q) > 2 else 0)-7+7*i/len(S_)) for i, q in enumerate(S_)]; [B.koy('calgi', yay(S_, ses_, B.rn(), atak=.035, birak=.08, dip=.75, parlak=.9, hisir=.12, vib=0), t0, g-2, p, {'oda': -10}) for p in (-.3, .25)]
    for i, u in enumerate(np.arange(0, 32, 2)): vur(B, float(H(u)), 'dum' if i % 2 == 0 else 'tek', -17+6*i/16-(0 if i % 2 == 0 else 3), 0)
    # kapalı kapının ardında koşan ayaklar; kapı patlar, rahip sıçrar, çimde dört adım, topuk vurup durur
    t, k = a['D01_kosar'], a['D01_kapi']; Y = {'acik': -7}; x = alc(hizla(kayit('adim', .1, 60.)[int(.60*SR):], 1.75)[:int((k-t)*SR)], 750, n=1); ses(B, uclar(x, .15, .02)*db(REF-gur(x)), t, -13, .3, {'karin': -8}); ses(B, kapi_patlar(B.rn()), k-.003, -6.5, .35, {'acik': -8}); ses(B, esinti(.34, B.rn(), 260, 2600, .45), a['D01_sicrar'], -17, .25, Y)
    for i in range(4): ses(B, cim_adim(B.rn(), i), a[f'D01_adim_{i+1}']-.004, -11.5+.8*i, .22-.07*i, Y)
    ses(B, savrulan_bez(1.05, B.rn(), 7.5, 0.), a['D01_adim_1']-.05, -19, .1, Y); ses(B, cim_adim(B.rn(), 5), a['D01_iner']-.004, -7.5, .05, Y); ses(B, alc(tahta(.6, B.rn(), 1.2), 900, n=1), a['D01_iner']-.004, -11, .05, Y); vur(B, m(a['D01_iner']), 'davul', -12, 0, .7); ses(B, yumru(hizla(odun('wood_hit_05'), .7), 2.), a['D01_mizrak_yere']-.003, -10, .15, Y)
    # rahip bağırır: müzik yok sayılır, yalnız dip ses ve ürken kalabalık
    k = KAL('soz'); yatak(B, k, [(e('D01')-.35, 0), (e('D01')+1.2, .30), (e('D02'), .5), (e('D02$'), .45), (e('D03$')-.1, .35), (e('D03$')+.25, 1), (e('D04')+.4, .4), (e('D04$'), .5), (e('D05'), .25), (a['D05_firlar'], .1), (a['D05_saplanir'], 0)], -9, 0, {'acik': -11})
    dem(B, 'F#1 F#2', m('D02')-.1, m('D05')+.3, -16, atak=.5); titre(B, 'C#3 G3', m('D03'), m('D04$')+.4, -20, ((0, .3), (.45, 1), (1, .35)))
    # mızrağın ucundan atın karnına: karanlık yayılır, gözler açılır; "ya başka bir hile"de aynı karın alevle dolar, bir anda söner
    t, k = a['D03_karanlik'], a['D03_gozler']; ses(B, esinti(k-t+.12, B.rn(), 65, 620, .82), t, -13, 0, {'karin': -5}); ses(B, soluk(B.rn()), k, -20, .1, {'karin': -6}); t, k = a['D03_alev'], a['D03_alev_biter']; ses(B, alev_kukrer(k-t, B.rn()), t, -6.5, 0, {'karin': -8})
    # mızrak
    t = a['D05_saplanir']; titre(B, 'F#3 C#4 F#4', m('D05'), m(t)-.01, -9.5, ((0, .06), (.55, .28), (.9, .8), (1, 1)), birak=.02)
    for i in range(16): u = i/15; vur(B, m('D05@kaldırıp')+(m(t)-m('D05@kaldırıp')-.05)*(1-(1-u)**1.15), 'dum', -23+9*u, 0)
    fl = float(np.clip(t-a['D05_firlar']+.08, .20, .49)); ses(B, savrulan_bez(max(.5, a['D05_firlar']-a['D05_yaylanir']), B.rn(), 3.2, 0.), a['D05_yaylanir']+.25, -17, .25, {'acik': -9}); ses(B, nefes_guc(B.rn()), a['D05_firlar']-.20, -15, .25, {'acik': -10}); ses(B, mizrak_saplan(B.rn(), fl), t-fl, -3, 0, {'karin': -9, 'acik': -11})          # bütün gövdesiyle atar: etek, soluk, ıslık, yarılan tahta
    [ses(B, hizla(odun(ad), h), t+q, g, p, {'karin': -8, 'acik': -11}) for ad, h, q, g, p in (('wood_cracking_04', .9, .62, -17, .1), ('wood_cracking_01', .75, .95, -19, .15), ('wood_cracking_03', .7, a['D06_inilti']-t-.10, -15, .1))]          # yarık damar boyunca uzar
    # at inler: tahta ve hava, hayvan değil
    s = max(.2, e('D06$')-a['D06_inilti']); ses(B, zarfla(at_inler(B.rn()), [(0, .45), (s, .65), (s+.25, 1), (2.8, 1)]), a['D06_inilti'], -3, 0, {'karin': -6, 'acik': -9})
    # sopalar kalkar, yarıda kalır
    t0, t1 = m('D07@O'), m(a['D07_truva'])-.03; q = dict(kabar=.0, birak=.05, atak=.9, parlak=.75, vib=14); [dem(B, n, t0+i*.18, t1, g, {'oda': -9, 'salon': -16}, **q) for i, (n, g) in enumerate((('F#2', -11), ('C#3', -12.5), ('E4', -12.5), ('A#4', -12), ('E5', -14)))]; titre(B, 'F#4', m(a['D07_sopalar_kalkar']), t1, -14, ((0, .1), (1, 1)), birak=.04)
    # "Truva bugün ayaktaydı": bir an gün ışığı: ezginin başı en açık hâliyle; gölge gelince yarım kalır
    t0, t1 = m(a['D07_truva']), m(a['D07_yarida_kalir']); O_ = {'oda': -9, 'salon': -12}; kaval_ezgi(B, ezgi('A', 0, 6, 12), Harita((0, t0), (6, t1)), -6.5, .1, O_, son=t1, birak=.05); [tel(B, t0+i*.03, n, -8-.5*i, 'lir', -.2+.1*i, O_, sus=t1-t0) for i, n in enumerate('D3 A3 D4 F#4 A4'.split())]; dem(B, 'D3 A3', t0, t1, -12, O_, atak=.12, birak=.06); dem(B, 'F#1 F#2', t1-.2, m('D08')+.3, -14, O_, atak=.4, birak=.7)
    # bağırış: bütün başlar aynı anda döner, sonra savrulan bakış
    t = a['D08_bagiris']; x = alc(hizla(kayit('calkanti_1', 0., 260.)[int(2.12*SR):int(2.54*SR)], .72), 3000, n=1); ses(B, uclar(x, .03, .12)*db(REF-gur(x)), t-.03, -15, -.6, {'acik': -5}); vur(B, m(t), 'davul', -14, -.2, .7); x = bagiris(B.rn()); ses(B, x*db(REF-gur(x)), e('D08@koptu')+.10, -7, -.4, {'acik': -6}, -3)          # önce tek bir çoban seslenir, söz bitince kalabalık patlar
    ses(B, esinti(.6, B.rn()), a['D08_savrulur']-.42, -13, -.3)
@bolum('E', 'E01', 'F01')
def b_E(B):
    a = AN; r = B.r; k, al = KAL('soz'), KAL('alay'); u1 = e('E03@Beni')
    yatak(B, k, [(e('D08$'), 0), (e('E01'), .9), (e('E01$'), .8), (e('E02$'), 1), (a['E03_bas_kalkar'], .8), (u1, .35), (a['E04_kalabalik_susar'], .12), (e('E04'), 0)], -8.5, 0, {'acik': -11}); yatak(B, al, [(e('E01$'), 0), (a['E02_ususur'], .75), (e('E02$')+.1, 1), (e('E03'), .6), (a['E03_bas_kalkar'], .35), (u1-.2, 0)], -8, .15, {'acik': -9})
    for i, t in enumerate(np.arange(m('E01')-.1, m('E02')-.2, .84)): vur(B, t, 'dum', -15 if i % 2 == 0 else -18, -.1)
    dem(B, 'B1 F#2', m('E01')-.3, m('E02')+.2, -18); t = a['E01_ip']; ses(B, gicirti(.75, ((0, 12), (.5, 30), (1, 14)), B.rn(), 1.4, .25, 1.2, .6), t, -14, .2); ses(B, kapi_gicir(.32, B.rn(), (.9, 1.2), (0, .02)), t-.05, -12, .1); ses(B, tahta(.6, B.rn(), 1.3, .4), a['E01_itme'], -12, -.2)
    t = a['E01_duser']; ses(B, camur(B.rn()), t, -5, 0, {'acik': -10}); vur(B, m(t), 'davul', -10, 0, .8); ses(B, camur(B.rn()), a['E02_taklit'], -15, .35, {'acik': -9}); ses(B, gicirti(.55, ((0, 10), (.5, 22), (1, 9)), B.rn(), 1.3, .3, 1., .6), e('E04$')+.28, -18, .1); ef(B, 'sasma_1', a['E05_dogrulur']-.25, -13, .1, .2, 1.4, .05, .4, yan={'acik': -8}); [ses(B, alc(tahta(.25, B.rn(), .7, .6), 900, n=1), a[f'E06_hop_{i+1}'], -19, .45, {'acik': -10}) for i in range(3)]; ses(B, esinti(.55, B.rn(), 450, 3200, .7), a['E06_hop_3'], -19, .45, {'acik': -12})          # göremeyen çocuk hoplar; kepi fırlar, donma havada yakalar
    # alay: ezgi sıkıştırılır, nispet olur
    H = Harita((0, m('E02@alay')), (16, m('E02@alay')+16*.148)); [(kaval_ezgi(B, [(b, d*.55, n+12) for b, d, n in ezgi('A')], Harita((0, t), (16, t+16*.148)), -10.5, p, {'acik': -8}, vib=0), [vur(B, t+j*.148, 'dum' if j % 4 == 0 else 'tek', -16 if j % 4 == 0 else -20, p) for j in range(0, 15, 2)]) for t, p in ((float(H(0)), -.4), (float(H(16)), .4)) if t < m('E03')-.2]
    # baş kalkar: tek viol, ezgi yalvarır; "Sustular"ın altında yalnız onun mi'si kalır
    H = Harita((0, m(u1)-.06), (8, m('E03$')-.35), (16, m('E05')-.1)); yay_ezgi(B, ezgi('A'), H, -7.5, 'tenor', -.1, {'oda': -7, 'salon': -16}, kisi=1, vib=20, kabar=.45, parlak=.9); dem(B, 'B1 F#2', m(u1), m('E05')+.2, -19); dem(B, 'D3', float(H(8)), m('E05'), -22)
    # "Ne olduysa anlatacağım": B01'deki lirin tıpatıp aynı cümlesi (anlatan aynı adam)
    dem(B, 'E2 B2', m('E05')-.2, m('E05@Ne')+.2, -20); t0 = m('E05@Ne')-.08; h = (m(a['B02_mine'])-m('B01')+.08)/16; H = Harita((0, t0), (16, t0+16*h)); son = m('E06')-.25; O_ = {'oda': -9, 'salon': -17}; s_ = B.r; B.r = np.random.default_rng(int(hashlib.md5(b'B').hexdigest()[:8], 16)); tel_ezgi(B, ezgi('A', 0, 9), H, -6.5, 'lir', .05, O_, sus=2.2); B.r = np.random.default_rng(5)
    for u, n, g in ((0, 'B2', -9), (0, 'F#3', -13), (4, 'D3', -14), (6, 'A2', -10), (6, 'E3', -14), (8, 'E2', -9), (8, 'B2', -13)): tel(B, float(H(u)), n, g, 'bas' if nota(n) < 48 else 'lavta', -.25, O_)
    B.r = s_; dem(B, 'B1 F#2', t0, float(H(8)), -20); dem(B, 'E2 B2', float(H(8))-.3, son, -20)
    # altın iplik: dudaktan çıkan ince, yüksek ses; donmadan sonra da ortam sürer
    dem(B, 'F#6', m('E05@Ne'), m('E06')+.1, -25, {'salon': -5}, vib=4, kabar=.6, atak=1.6)
    [tel(B, m(a[f'E05_kulak_{i+1}']), n, -17-.3*i, 'altin', (-.4, .1, -.2, .35, .5, .2)[i % 6], {'salon': -7}, sus=.12) for i, n in enumerate(('E6', 'D6', 'C#6', 'B5', 'A5', 'F#5'))]; tel(B, m(a['E06_krala']), 'E5', -11, 'altin', 0, {'salon': -6}, sus=.5)          # kulaktan kulağa (H04'te yalan yine bu yoldan yürür); donmadan sonra krala varır
    yatak(B, k, [(e('E05'), 0), (e('E05')+1.5, .5), (e('E06'), .8), (e('E06$'), 1), (D[0]+.9, 1), (e('F01@kurnazların'), .55), (e('F01$'), .6), (e('F02'), .8), (e('F03'), .8), (e('F03$'), .5), (e('F04')+.6, 0)], -13, 0, {'acik': -10}); yatak(B, su(), [(e('E05')+.5, 0), (e('E06'), .8), (D[0]+.9, .8), (e('F01$'), .3), (e('F02$'), .5), (e('F04'), 0)], -18)
@bolum('EF', 'E06', 'F02')
def b_EF(B):
    """birinci donmanın kestiği cümle: ikinci fa#'in ortasında kesilir, görüntü yürüyünce aynı örnekten sürer; "ve…"de do#'te yarım kalır"""
    u = .40; H = Harita((0, m(D[0])-5*u), (5, m(D[0])), (24, m(AN['F01_iplik_duser'])-.02)); son = float(H(24)); L = ezgi('AK', 0, 24); O_ = {'salon': -7}
    yay_ezgi(B, L, H, -7.5, 'tiz', -.15, {'oda': -9, 'salon': -13}, son=son, kisi=2, vib=16, kabar=.4, birak=.22); tel_ezgi(B, [(b, d, n+12) for b, d, n in L], H, -9, 'altin', .2, O_, son=son, sus=2.)
    ak = lambda v: 'F#2 D3 A3 D4 E4 A4 D5' if v < 6 else 'C#3 E3 A3 C#4 E4 A4 C#5' if v < 8 else 'E2 B2 G3 B3 D4 F#4 B4' if v < 12 else 'A2 E3 G3 B3 D4 E4 A4' if v < 16 else 'B2 F#3 A3 B3 D4 F#4 A4' if v < 22 else 'F#2 C#3 A3 C#4 E4 A4 C#5'
    ceng(B, H, 0, 23.9, ak, -15.5, 1., (0, 2, 4, 5, 3, 4), O_, .12, son=son-.1); konsort(B, [(float(H(0)), 'F#2 D3 A3 D4'), (float(H(6)), 'C#3 E3 A3 C#4'), (float(H(8)), 'E2 B2 G3 D4'), (float(H(12)), 'A2 E3 G3 D4'), (float(H(16)), 'B2 F#3 A3 D4'), (float(H(22)), 'F#2 C#3 A3 E4'), (son, None)], -12.5, 2, {'salon': -8}, birak=.3)
@bolum('F', 'F02', 'G01')
def b_F(B):
    """altın masal: filmin en güzel müziği. Altı uzun cümle (A K B C A K), altı kez aldatıcı karar; son re "adımdı" sözüne, evi olmayan bir akorla düşer"""
    a = AN; r = B.r; S_ = {'salon': -6}; O_ = {'oda': -9, 'salon': -13}
    # iplik düşer (F01'in sonu), yerde yatar; kalabalık ısrar edince kalkar
    t = m(a['F01_iplik_duser']); [tel(B, t+i*.085+.004*i*i, n, -15-i*1.1, 'altin', .3-.1*i, S_, sus=.5) for i, n in enumerate(('B5', 'A5', 'F#5', 'E5', 'C#5', 'B4', 'F#4'))]; tozu(B, t+.1, n=6, sure=1.2, g=-23)
    t = m(a['F03_uc_cikar']); tel(B, t, 'E5', -14, 'altin', .3, S_, sus=.35); [(tel(B, m(a[f'F03_el_{i+1}']), n, -15+i, 'altin', p, S_, sus=.09), ses(B, alc(tahta(.2, B.rn(), .5, .9), 1400, n=1), a[f'F03_el_{i+1}']-.003, -19, p, {'salon': -11})) for i, (n, p) in enumerate((('A4', .35), ('B4', .0), ('E5', -.3)))]; ses(B, esinti(.30, B.rn(), 260, 2000, .4), a['F03_baslar_doner']-.05, -20, 0, {'salon': -10})          # uç dudaktan çıkar, üç el yakalar, başlar döner
    [(tel(B, m(a[k])+i*.02, n, -11, 'altin', -.2+.3*i, S_, sus=.45), i == 0 and ses(B, kapi_gicir(.26, B.rn(), (1., 1.3), (0, .02)), a[k]-.04, -17, .2, {'salon': -9})) for k, q in (('F03_cekis_1', 'A3 E4'), ('F03_cekis_2', 'B3 F#4')) for i, n in enumerate(q.split())]; ses(B, kapi_gicir(.26, B.rn(), (1., 1.3), (0, .02)), a['F03_iplik_kalkar']-.04, -12, .2, {'salon': -9})          # ipliğe iki asılış; üçüncüde kalkar
    t = m(a['F03_iplik_kalkar']); t1 = m('F04@Eve')-.12; L = N('A2 E3 A3 B3 D4 E4 G4 A4 C#5 E5'); [tel(B, t+(t1-t)*(i/len(L))**.92, n, -17+.7*i, 'altin', -.5+.1*i, S_) for i, n in enumerate(L)]; dem(B, 'A2 E3', t, t1+.3, -17, S_, atak=1.0, kabar=.5); tozu(B, t1-.7, n=5, sure=.8, g=-24)
    # büyük şarkı
    H = Harita((0, t1), (16, m('F05')-.05), (32, m('F05@dönüş')-.08), (48, m('F06@ortaya')-.02), (64, m('F07')-.05), (72, m('F07@adımdı')+.02)); G = {}
    AK = {0: ('F#2 D3 A3 D4 E4 A4 D5', 'F#2 D3 A3 E4'), 6: ('C#3 E3 A3 C#4 E4 A4 C#5', 'C#3 E3 A3 E4'), 8: ('E2 B2 G3 B3 D4 F#4 B4', 'E2 B2 G3 D4'), 12: ('A2 E3 G3 B3 D4 E4 A4', 'A2 E3 G3 D4'),
          16: ('B2 F#3 A3 B3 D4 F#4 A4', 'B2 F#3 A3 D4'), 22: ('F#2 C#3 A3 C#4 E4 A4 C#5', 'F#2 C#3 A3 C#4'), 24: ('G2 D3 G3 B3 D4 F#4 B4', 'G2 D3 B3 D4'), 28: ('E2 B2 G3 B3 D4 F#4 A4', 'E2 B2 G3 D4'),
          32: ('G2 D3 G3 B3 D4 F#4 B4', 'G2 D3 B3 F#4'), 38: ('F#2 D3 A3 D4 F#4 A4 D5', 'F#2 D3 A3 F#4'), 40: ('F#2 C#3 A3 C#4 E4 A4 C#5', 'F#2 C#3 A3 E4'), 44: ('B2 F#3 A3 D4 F#4 A4 D5', 'B2 F#3 A3 D4'),
          48: ('E2 B2 G3 B3 D4 G4 B4', 'E2 B2 G3 D4'), 54: ('B2 F#3 B3 D4 F#4 B4 D5', 'D3 F#3 B3 D4'), 56: ('A2 E3 G3 D4 E4 A4 D5', 'A2 E3 G3 D4'), 60: ('A2 E3 G3 C#4 E4 G4 C#5', 'A2 E3 G3 C#4'),
          64: ('F#2 D3 A3 D4 F#4 A4 D5', 'F#2 D3 A3 F#4'), 70: ('A2 E3 G3 C#4 E4 G4 A4', 'A2 E3 G3 E4')}
    ks = sorted(AK); ak = lambda u: AK[[k for k in ks if k <= u+1e-6][-1]][0]; L = ezgi('AKBCK', 0, 72); son = m('F07@adımdı')+.02
    kaval_ezgi(B, [(b, d, n+12) for b, d, n in L if b < 32], H, -7.5, .12, {'salon': -7}, vib=12); yay_ezgi(B, [q for q in L if 16 <= q[0] < 32], H, -13, 'tiz', -.25, O_, vib=16, kabar=.45)       # ikinci cümlede viol alttan katılır
    yay_ezgi(B, [q for q in L if 32 <= q[0] < 56], H, -7.5, 'tiz', -.15, {'oda': -9, 'salon': -9}, vib=20, kabar=.45, parlak=.85, kisi=3); kaval_ezgi(B, [(b, d, n+12) for b, d, n in L if 32 <= b < 48], H, -12.5, .25, {'salon': -7}, vib=12)
    tel_ezgi(B, [(b, d, n+12) for b, d, n in L if 48 <= b < 64], H, -10, 'altin', .15, S_, sus=3.); kaval_ezgi(B, [(b, d, n+12) for b, d, n in L if b >= 64], H, -8.5, .12, {'salon': -7}, vib=12, son=son); yay_ezgi(B, [q for q in L if q[0] >= 64], H, -11, 'tiz', -.2, O_, son=son, vib=16)
    ceng(B, H, 0, 16, ak, -16, .6667, (0, 2, 4, 5, 3, 4), S_, .10, k=1.); ceng(B, H, 16, 32, ak, -14.5, .6667, (0, 2, 4, 5, 3, 4, 6, 4, 3, 5, 4, 2), S_, .12, k=1.); ceng(B, H, 32, 48, ak, -13, .6667, (0, 3, 5, 6, 4, 5, 6, 5, 3, 4, 5, 3), S_, .08); ceng(B, H, 48, 53, ak, -15, 1., (0, 3, 5, 4), S_, .2); ceng(B, H, 64, 71, ak, -14, .6667, (0, 2, 4, 5, 6, 5, 4, 6, 5, 3, 4, 2), S_, .1, son=son)
    bag = [(float(H(k)), AK[k][1]) for k in ks if k < 56]; konsort(B, bag[:4]+[(float(H(16))+.05, None)], -15, 1, S_, kabar=.4, parlak=.45, kis=(0, -1, 0, 1)); konsort(B, bag[4:8]+[(float(H(32))+.05, None)], -12.5, 2, S_, kabar=.4, kis=(0, -1, 0, 1)); konsort(B, bag[8:]+[(float(H(56)), None)], -10, 3, S_, kabar=.45, parlak=.65, kis=(0, 0, 0, 1)); konsort(B, [(float(H(k)), AK[k][1]) for k in ks if k >= 64]+[(son, None)], -11, 2, S_, birak=.5, kabar=.4)
    Q = ((0, 'F#1', -11), (8, 'E2', -13), (16, 'B1', -12), (24, 'G1', -11.5), (32, 'G1', -10), (40, 'F#1', -11), (48, 'E2', -12), (64, 'F#1', -11), (71.5, 0, 0)); [tel(B, float(H(u)), n, g, 'bas', -.1, O_, sus=float(H(v))-float(H(u))-.05) for (u, n, g), (v, _, _) in zip(Q, Q[1:])]
    halo(B, 'A4', m(a['F05_apollon'])-.3, float(H(24))+1, -23); halo(B, 'D5', m(a['F05_apollon'])+.2, float(H(24))+1, -26); tozu(B, m(a['F05_apollon'])-.05, n=9, sure=1.6, g=-20)
    yatak(B, dongule(kayit('firtina', .3, 120.), 1.), [(a['F04_denize_kesme']-.02, 0), (a['F04_denize_kesme']+.10, .22), (a['F04_dalga']-1.3, .30), (a['F04_dalga'], .9), ((a['F04_dalga']+a['F04_dalga_2'])/2, .5), (a['F04_dalga_2'], 1), (a['F04_dalga_2']+.7, .4), (e('F05')+.5, 0)], -16, 0, {'salon': -7}, -4); [(ef(B, 'water', a[k]-.19, g, p, .1, 1.9, .02, .6, hiz=1.5, yan={'salon': -6}), vur(B, m(a[k]), 'davul', g-4, 0, .6, S_)) for k, g, p in (('F04_dalga', -5, -.3), ('F04_dalga_2', -4, .3))]; titre(B, 'D3 A3', m(a['F04_dalga'])-1.2, m('F05')+.2, -18, ((0, 0), (.6, 1), (1, 0)), yan=S_)
    # on gün susar: çeng durur, on küçük tel; sonra isim
    for i in range(10): tel(B, m(a[f'F06_gun_{i+1}']), 'E6' if i % 2 == 0 else 'D6', -21+.4*i, 'altin', -.4+.09*i, S_, sus=.07); ses(B, bicak_centik(B.rn()), a[f'F06_gun_{i+1}']-.01, -21+.3*i, -.4+.09*i, {'salon': -10})
    titre(B, 'A2 E3 G3', m('F06@Sonra')-.2, m('F07')-.05, -14, ((0, .15), (.7, 1), (1, .4)), yan=S_)
    t = a['F06_serit_supurur']; ses(B, esinti(.52, B.rn(), 500, 4300, .45), t-.06, -15, .1, {'salon': -8}); ses(B, yaldiz_pul(.55, B.rn(), 16., ((0, .6), (.4, 1), (1, 0))), t+.04, -17, .1, {'salon': -9})          # şerit çentikleri süpürür
    # "Benim adımdı": re gelir ama altındaki toprak çekilmiştir
    t = son; dem(B, 'Bb1 F2', t, m('F08')+.6, -11, {'salon': -7}, atak=.25, kabar=.2); [tel(B, t+i*.05, n, -9-i, 'altin' if i else 'bas', 0, S_) for i, n in enumerate(('Bb1', 'F3', 'Bb3', 'D4', 'A4'))]; yay_ezgi(B, [(0, 1, nota('D5'))], Harita((0, t), (1, m('F08')+.2)), -10.5, 'tiz', -.1, {'salon': -7}, vib=14, kabar=.1, birak=1.2)
    # kaçış, kopan ip, bataklıkta gece
    for i, t in enumerate(np.arange(m('F08')-.1, m('F08@koparıp')-.1, .30)): vur(B, t, 'dum', -17+3*min(1, i/6)-(3 if i % 2 else 0), 0, yan={'salon': -10}); i % 2 == 0 and tel(B, t, ('D2', 'D2', 'F2', 'E2')[(i//2) % 4], -13, 'bas', 0, S_, sus=.4)
    [ses(B, kapi_gicir(.32, B.rn(), (.9, 1.15), (0, .02)), a[k]-.05, g, .1, {'salon': -8}) for k, g in (('F08_cekis_1', -14), ('F08_cekis_2', -12))]; ses(B, camur(B.rn()), a['F08_camur'], -7, 0, {'salon': -9}); vur(B, m(a['F08_camur']), 'davul', -13, 0, .7, S_); t = a['F08_mizrak']; ses(B, tahta(.5, B.rn(), .8, 1.1), t, -12, .3, {'salon': -9}); ef(B, 'mizrak', t, -14, .3, .80, 2.2, .003, .5, yan={'salon': -8})
    [ses(B, tahta(.25, B.rn(), .42, 1.3), a[k]-.004, g, .15, {'salon': -11}) for k, g in (('F08_tel_1', -17), ('F08_tel_2', -14))]; ses(B, esinti(.46, B.rn(), 70, 460, .55), a['F07_bicak_golgesi']-.25, -14, 0, {'salon': -9})          # ip tel tel kopar; bıçağın gölgesi yüze oturur (ses değil, nefes)
    t = a['F08_ip_kopar']; ses(B, uclar(kapi_gicir(.42, B.rn(), (.9, 1.2), (0, .05)), .1, .02), t-.40, -13, .2, {'salon': -9}); x = tahta(1., B.rn(), .55, 1.2); ses(B, x, t, -8, .1, {'salon': -7}); tel(B, m(t), 'D2', -7, 'altin', 0, S_, v=.95); tel(B, m(t)+.01, 'A2', -9, 'altin', 0, S_, v=.95)
    x = dongule(kayit('saz', 0., 200.), 1.); yatak(B, x, [(e('F08@Bütün')-.6, 0), (a['F08_sazlar'], 1), (e('F08@bensiz'), .55), (e('F08$'), .45), (e('F09')+.6, 0)], -13, 0, {'salon': -10}); ses(B, cirpir(6.5, B.rn(), 4), e('F08@Bütün')-.2, -24, 0, {'salon': -8})
    H2 = Harita((0, m('F08@Bütün')-.1), (16, m('F08$')+.25), (32, m('F09$')-.05)); yay_ezgi(B, ezgi('C'), H2, -10.5, 'tenor', -.1, {'salon': -7}, vib=16, kabar=.4, parlak=.5, uc=5500, kisi=3)
    [tel(B, float(H2(u)), n, -14, 'altin', p, S_) for u, n, p in ((0, 'B3', -.3), (2, 'E5', .3), (4, 'D5', .1), (6, 'B3', -.2), (8, 'A3', -.4), (9.5, 'E5', .3), (11, 'D5', .2), (12.5, 'A4', 0), (14, 'C#5', .1))]; dem(B, 'E3 B3', float(H2(0)), float(H2(8)), -17.5, S_); dem(B, 'A2 G3', float(H2(8))-.1, float(H2(16)), -17.5, S_); ef(B, 'deniz', a['F08_gemiler_gider']-.4, -16, .3, .2, 3.6, .8, 1.6, yan={'salon': -6})
    # evi yok: ezgi tek nefese iner, notaları seyrelir, toza dağılır
    L = [q for q in ezgi('A') if q[0] not in (6, 12)]; kaval_ezgi(B, [(b, d+(1 if b == 4 else 0)+(2 if b == 8 else 0), n+12) for b, d, n in L], Harita((0, float(H2(16))), (16, float(H2(32)))), -8.5, .1, {'salon': -6}, vib=14, soluk=.9)
    [tel(B, float(H2(16+u)), n, -14-g, 'altin', p, S_) for u, n, p, g in ((0, 'D3', -.3, 0), (0, 'A3', -.1, 1), (3.5, 'E5', .3, 1), (6, 'C#3', -.3, 1), (8, 'B2', -.3, 1), (9, 'D5', .3, 3), (11, 'F#4', .1, 4))]; tozu(B, float(H2(26)), n=12, sure=3.2, g=-22)
    [tozu(B, m(a[q]), n=3, sure=.5, g=-25) for q in ('F09_ev_toz', 'F09_yol_toz', 'F09_cocuk_toz')]
    # ağladı; damla yere değince altın halka bütün şehre yayılır
    t = m(a['F10_agladi']); tel(B, t, 'A5', -10, 'altin', .1, {'salon': -4}); tel(B, t+.02, 'D2', -13, 'bas', 0, S_)
    t = a['F11_damla_yere']; ses(B, damla(B.rn()), t, -9, .1, {'salon': -4}); vur(B, m(t), 'davul', -14, 0, .5, S_); [tel(B, m(t)+.02+i*.06, n, -9-.9*i, 'altin', (-.1, .2, -.35, .5, -.7)[i], {'salon': -5}) for i, n in enumerate(('B4', 'D5', 'F#5', 'B5', 'D6'))]
    # acıyanlar: ılık viol topluluğu; "Artık bizdensin" sonuna do#'e varır ve ikinci donma onu re'ye varmadan keser
    H3 = Harita((0, m('F11')-.12), (23.72, m(D[1])), (32, m(D[1])+(8.28)*.40)); L = ezgi('BK'); C3 = [(0, 'G2 D3 B3 F#4'), (6, 'F#2 D3 A3 F#4'), (8, 'F#2 C#3 A3 E4'), (12, 'B2 F#3 A3 D4'), (16, 'E2 B2 G3 D4'), (20, 'G2 D3 B3 D4'), (22, 'A2 E3 G3 E4'), (23.4, 'A2 E3 G3 C#4'), (24.02, 'B2 F#3 B3 D4'), (28, 'G2 D3 B3 D4')]
    konsort(B, [(float(H3(u)), c) for u, c in C3]+[(float(H3(33)), None)], -10, 3, S_, kabar=.4, parlak=.6, birak=2.2, kis=(0, 0, 0, .5)); yay_ezgi(B, L, H3, -7, 'tiz', -.1, {'oda': -8, 'salon': -10}, vib=20, kabar=.45, parlak=.85, kisi=3, bag=1.); tel_ezgi(B, L, H3, -11, 'lavta', .3, {'salon': -9}, sus=2.2); ceng(B, H3, 0, 22, lambda u: {0: 'G2 D3 G3 B3 D4 F#4 A4', 8: 'F#2 C#3 A3 C#4 E4 F#4 A4', 12: 'B2 F#3 A3 D4 E4 F#4 A4', 16: 'E2 B2 G3 B3 D4 E4 G4'}[max(k for k in (0, 8, 12, 16) if k <= u+1e-6)], -17, 1., (0, 2, 4, 5, 3, 4), S_, .25)
    ses(B, gicirti(.30, ((0, 44), (1, 14)), B.rn(), 1.2, .15, .8, .9), a['F11_dugum_cozulur']-.04, -15, .1); [ses(B, tahta(v, B.rn(), b, 1.), a['F12_asa']+q, g, -.25, {'acik': -8}) for q, v, b, g in ((0, .6, .75, -11), (.17, .3, .6, -17))]; ses(B, esinti(.30, B.rn(), 200, 1800, .4), a['F12_sarilir']-.12, -16); vur(B, a['F12_sarilir'], 'dum', -11, 0, .35, {'oda': -8}, 'efekt'); [vur(B, a['F12_sarilir']+q, 'dum', g, 0, .2, {'oda': -8}, 'efekt') for q, g in ((.40, -16), (.62, -17))]
    yatak(B, dongule(kayit('saz', 0., 300.), 1.), [(e('F13')-.10, 0), (e('F13')+.25, .8), (a['F13_ip_dolanir']-.1, 1), (a['F13_ip_sikar']+.1, 0)], -15, .1, {'salon': -10}); ses(B, gicirti(.55, ((0, 26), (1, 64)), B.rn(), .8, .2, 1., 1.), a['F13_ip_dolanir']-.03, -12, -.2, {'salon': -10}); ses(B, kapi_gicir(.5, B.rn(), (.8, 1.05), (0, .03)), a['F13_ip_sikar']-.02, -11, 0, {'karin': -8})
    # taç havada: savrulan hava donmayla kesilir, çözülünce sürer; otlara yumuşak düşer (çınlama yok)
    t, k = a['F12_tac_kayar'], a['F13_tac_duser']; ses(B, esinti(k-t+.06, B.rn(), 240, 2100, .62), t, -16, .1, {'oda': -12}); ses(B, alc(bez_vur(B.rn()), 1500, n=1), k-.004, -11, .1, {'oda': -12}); ses(B, alc(tahta(.5, B.rn(), 1.3, .4), 900, n=1), k-.004, -13, .1, {'oda': -12}); ses(B, yaprak(B.rn(), .5), k, -17, .1, {'oda': -12})
    t = a['F11_ip_duser']; ses(B, tahta(.3, B.rn(), .7, 1.1), t+.16, -15, .1); ses(B, esinti(.35, B.rn(), 500, 3500), t-.16, -19, .1); yatak(B, KAL('fisilti'), [(e('F11')-.3, 0), (e('F11@acıyordu'), .8), (e('F12')-.2, .2), (e('F12$'), .35), (D[1]+.9, .35), (e('F13$'), 0)], -15, 0, {'salon': -10})
@bolum('G', 'G01', 'H01')
def b_G(B):
    a = AN; O_ = {'oda': -8, 'salon': -15}; S_ = {'salon': -6}
    # kralın sorusu: ağır, dürüst viol topluluğu
    konsort(B, [(m('G01')-.2, 'B1 F#2 D3 F#3'), (m('G02')-.1, 'E2 B2 G3 E4'), (m('G02@niye'), 'F#2 C#3 A3 F#4'), (m('G02@Adak')-.1, 'D2 A2 F#3 D4'), (m('G02@savaş')-.1, 'F#2 C#3 A#3 E4'), (m('G02$')+.35, None)], -12.5, 2, O_, parlak=.5, birak=.6)
    t = m('G03@doğruydu')+.05; [tel(B, t+i*.03, n, -10-i, 'lavta', 0, O_) for i, n in enumerate(('D4', 'A3', 'D3'))]; t = m(a['G03_yanlis'])+.35; tel(B, t, 'E4', -9, 'altin', .1, S_); tel(B, t+.42, 'C#4', -9, 'altin', .1, S_); tel(B, t+.02, 'G2', -14, 'altin', -.3, S_)                  # aynı soru, altın tel: mi do#, cevap yok
    ses(B, tahta(.6, B.rn(), 1.2), a['G02_kapak'], -13, 0, {'karin': -5}); t = m(a['G04_el_iner']); [tel(B, t+i*.055, n, -13-.5*i, 'altin', .5-.12*i, S_) for i, n in enumerate(('E6', 'C#6', 'B5', 'A5', 'F#5', 'E5', 'C#5', 'A4'))]          # yıldızlar elle birlikte iner
    # yemin: el kalkar, çeng göğe çıkar, yıldızlar
    t = m(a['G04_el_kalkar'])-.1; L = N('A2 E3 A3 B3 E4 F#4 A4 B4 C#5 E5 F#5 A5 B5 E6'); [tel(B, t+1.25*(i/len(L))**.9, n, -17+.35*i, 'altin', -.6+.09*i, S_) for i, n in enumerate(L)]; tozu(B, t+1.1, 'E6 F#6 A6 B6 C#7 E7', 14, 4.5, -23)
    H = Harita((0, m('G04@Neyi')-.05), (16, m('G05')-.15)); tel_ezgi(B, ezgi('A', ok=12), H, -10, 'altin', .1, S_, sus=3); konsort(B, [(t+.5, 'A2 E3 B3 E4'), (float(H(0)), 'D3 A3 E4 F#4'), (float(H(6)), 'C#3 A3 E4 A4'), (float(H(8)), 'B2 G3 D4 F#4'), (float(H(12)), 'A2 G3 D4 E4'), (m('G05')+.1, None)], -14, 2, S_, kabar=.4)
    # "geri gelecekler": altından tehdit, davul uzakta
    t = a['G05_burun']; H = Harita((0, m('G05')), (8, m(a['G05_karanlik'])), (12, m(t)-.10)); yay_ezgi(B, ezgi('K', 0, 12, -12), H, -11.5, 'pes', -.1, O_, kisi=3, dip=.7, vib=4, parlak=.7, birak=.08); [vur(B, float(H(u)), 'davul', g, 0, .6, S_) for u, g in ((0, -17), (4, -16), (6, -16), (8, -15))]; dem(B, 'B1', m('G05'), m(t)-.15, -17, birak=.1)
    vur(B, m(t), 'davul', -5, 0, 1., {'salon': -6}); ses(B, tahta(1., B.rn(), 2.7), t, -6, 0, {'salon': -8}); ef(B, 'water', t-.19, -8, .2, .1, 2.2, .02, .7, hiz=1.5, yan={'salon': -7}); dem(B, 'D2 A2 Eb3', m(t), m('G06')-.25, -10, S_, atak=.03, kabar=0., birak=.4, parlak=.8)          # karanlıktan dalan burun
    # Atena: aydınlık beşli; "yıkılır"da yer oynar
    t = m(a['G06_atena']); konsort(B, [(m('G06')-.1, 'A2 E3 B3 E4'), (t, 'D3 A3 E4 A4'), (m('G06@Ona')-.1, 'E2 B2 G3 E4'), (m('G06@şehriniz'), 'E2 Bb2 G3 C#4'), (m(a['G06_yikilir'])+.45, None)], -12, 2, S_, birak=.7); halo(B, 'A4', t-.2, m('G06@Ona')+.5, -22); [tel(B, t+i*.05, n, -12, 'altin', -.3+.1*i, S_) for i, n in enumerate('D3 A3 E4 A4 D5 F#5'.split())]
    t = a['G06_mizrak']; ef(B, 'mizrak', t, -13, .2, .79, 2., .003, .4, yan={'salon': -7}); ses(B, cirpinti(max(.3, a['G06_yikilir']-t-.05), B.rn(), 18, 900, 7000, .008)*.07, t+.05, 0, .1, {'salon': -8}); vur(B, m(a['G06_yikilir_2']), 'davul', -11, .1, .8, {'salon': -7}); vur(B, m(a['G06_olcu_1']), 'davul', -12, 0, .7, {'salon': -8}); ses(B, tahta(.9, B.rn(), 2.4), a['G06_olcu_1'], -7, 0, {'karin': -6, 'salon': -9}); ses(B, tahta(.9, B.rn(), 1.6), a['G06_olcu_3'], -8, .3, {'karin': -6, 'salon': -9})
    [ses(B, tas_kop(B.rn(), s), a[q]-.10, g, p, {'salon': -7}) for q, s, g, p in (('G06_yikilir', 1.7, -4, 0), ('G06_yikilir_2', 1.5, -6, .2))]; vur(B, m(a['G06_yikilir']), 'davul', -9, 0, .8, {'salon': -7}); ses(B, zarfla(hizla(kayit('rock_crash', .2, 70.), .6)*1., [(0, 0), (.05, 1), (1.2, .5), (2.6, 0)])*.12, a['G06_yikilir'], -3, 0, {'salon': -6}, -6)
    t = a['G06_simsek']; ef(B, 'thunder', t-.005, -7.5, -.1, 0., 2.6, .002, 1.4, us=.15, alt=60., yan={'salon': -9}); ses(B, kazma(B.rn(), 0., .8), t+.02, -11, .1, {'salon': -8})          # şimşek kuleye çarpar, taş çatlar
    # tuzak: ezgi en parlak hâliyle yürür, "kazanırsınız"da do#'te kesilir; şapkalar havaya fırlar
    t, k = a['G06_sapkalar'], a['G07_muzik_susar']; x = kayit('cheer_el_b', .1, 200.)[int(.2*SR):int(3.0*SR)]; ses(B, zarfla(x, [(0, 0), (.22, .8), (.55, 1), (k-t+.10, .9), (k-t+.12, 0)]), t-.12, -10.5, .1, {'salon': -8})
    H = Harita((0, m('G06@Bilerek')-.05), (16, m('G06@Çünkü')-.10), (24, m(a['G07_muzik_susar']))); son = m(a['G07_muzik_susar']); L = ezgi('AK', 0, 24); tel_ezgi(B, [(b, d, n+12) for b, d, n in L], H, -8, 'altin', .15, S_, son=son, sus=1.8); yay_ezgi(B, L, H, -8.5, 'tiz', -.15, O_, son=son, kisi=3, birak=.10, vib=14, parlak=.9); kaval_ezgi(B, [(b, d, n+12) for b, d, n in L if b >= 16], H, -10, .25, S_, son=son, birak=.08)
    ak = lambda u: 'D3 A3 D4 E4 F#4 A4 D5' if u < 6 else 'C#3 A3 C#4 E4 A4 C#5 E5' if u < 8 else 'E2 B2 G3 B3 E4 G4 B4' if u < 12 else 'A2 E3 A3 D4 E4 A4 D5' if u < 16 else 'B2 F#3 A3 D4 F#4 A4 D5' if u < 22 else 'A2 E3 G3 C#4 E4 G4 A4'
    ceng(B, H, 0, 23.6, ak, -14, .5, (0, 2, 4, 3, 5, 4, 6, 5), S_, .1, son=son-.05); konsort(B, [(float(H(0)), 'D3 A3 D4 F#4'), (float(H(6)), 'C#3 A3 C#4 E4'), (float(H(8)), 'E2 B2 G3 E4'), (float(H(12)), 'A2 E3 A3 E4'), (float(H(16)), 'B2 F#3 A3 F#4'), (float(H(22)), 'A2 E3 G3 E4'), (son, None)], -11, 2, S_, birak=.10, kabar=.3); [vur(B, float(H(u)), 'dum' if u % 4 == 0 else 'tek', -14 if u % 4 == 0 else -19, 0) for u in range(0, 24, 2)]
    ef(B, 'borazan', e('G06@savaşı')-.35, -13, .3, 1.32, 3.2, .02, .12, yan={'salon': -5}); [tel(B, m(a[q])+.05, n, -13, 'altin', p, S_, sus=.12) for q, n, p in (('G06_olcu_1', 'A5', -.4), ('G06_olcu_2', 'E5', .4), ('G06_olcu_3', 'B5', 0))]
    # "Alamazsınız": iplik gerilir, bağlanır
    dem(B, 'B1', m('G07@atı'), m('G08')-.2, -19, atak=1.2); t = a['G08_iplik_baglar']; q = a['G08_iplik_gecer']; ses(B, zarfla(kapi_gicir(t-q+.15, B.rn(), (1., 1.3), (0, .05)), [(0, .2), (t-q, 1), (t-q+.15, 0)]), q, -15, .2, {'salon': -9}); [tel(B, m(t)+i*.012, n, -8.5, 'altin', p, S_) for i, (n, p) in enumerate((('E5', -.45), ('C#5', .45)))]; ses(B, kapi_gicir(.55, B.rn(), (.6, .85), (0, .03)), t+.05, -15, .35, {'salon': -8}); ses(B, tahta(.6, B.rn(), 1.6), t+.42, -16, .35, {'salon': -8}); dem(B, 'C#6', m(t)+.10, m('H01')-.2, -23, S_, vib=3, kabar=.5, atak=.4)
@bolum('H', 'H01', 'I01')
def b_H(B):
    a = AN; r = B.r; O_ = {'oda': -8, 'salon': -13}
    # çarşaf gibi deniz, ağır tören
    yatak(B, su(), [(e('G08$')+.7, 0), (e('H01'), .8), (e('H01$'), .6), (a['H02_duz']-.30, .5), (a['H02_duz']+.14, .03), (a['H02_su_kabarir']-.05, .03), (a['H02_su_kabarir']+.6, .9), (e('H02$'), .8), (e('H03'), .7), (a['H03_kapanir'], .9), (e('H04')+1, .4), (e('H05'), .3), (e('H05$')+1.2, 0)], -9, 0, {'acik': -13})
    dem(B, 'B1 F#2', m('H01')-.3, m('H02')+.3, -17.5); [vur(B, t, 'dum', -15, -.1) for t in np.arange(m('H01')+.15, m('H01$')+.6, 1.24)]; H = Harita((0, m('H01')+.2), (8, m('H01@kurban'))); tel_ezgi(B, ezgi('A', 0, 8), H, -11, 'lavta', .15, O_, sus=2.4); tel(B, m('H01@İki')+.1, 'A4', -13, 'lavta', .3, O_); tel(B, m('H01@oğlu')+.1, 'F#4', -13, 'lavta', .35, O_)
    ef(B, 'mesale', a['H01_alev']-.05, -12, -.2, 0, 1.8, .02, .9, yan={'acik': -8}); ses(B, su_yarar(B.rn(), 1.6, .95), a['H02_sirtlar']-.10, -13, .1, {'acik': -8}); ses(B, lup(B.rn()), a['H01_tas_suya'], -9, .25, {'acik': -9}); [(ses(B, su_yarar(B.rn(), 2.6, (.84, .72)[k[-1] == '2']), a[k]-.22, g+1, p, {'acik': -7}), vur(B, m(a[k]), 'davul', g-3, p*.5, .8)) for k, p, g in (('H02_boyun_1', -.4, -7), ('H02_boyun_2', .4, -4))]; vur(B, m(a['H02_egilir']), 'davul', -8, 0, .9); ses(B, tisla(1.7, B.rn(), 1.25), a['H02_egilir']-.16, -8.5, 0, {'acik': -8})
    # tek düz ses; sonra su kabarır, iki çizgi yaklaşır
    dem(B, 'F#5', m(a['H02_duz'])-.25, m(a['H02_su_kabarir'])+.6, -19, {'salon': -7}, vib=2, atak=1.2); ses(B, su_kabarir(4.4, B.rn(), .52), a['H02_su_kabarir']-.75, -7.5, -.15, {'acik': -8}); t0, t1 = m(a['H02_su_kabarir'])-.2, m('H03')-.05
    titre(B, 'B1 F#2 C3 F3', t0, t1, -9.5, ((0, .1), (.45, .5), (.9, 1), (1, .8))); titre(B, 'C5 F#5', m(a['H02_yilanlar']), t1, -14, ((0, .05), (.8, .8), (1, 1)), 14.)
    for ses_, n0, p, g in (('tenor', nota('F#4'), -.5, -13), ('tenor', nota('C4'), .5, -13)):          # iki yılan: yarım seslerle birbirine dolanan iki viol
        q = [(n0+d, .30-.004*i, -5+6*i/26) for i, d in enumerate(([0, 1, 0, -1, 0, 1, 2, 1, 0, 1, 0, -1, -2, -1, 0, 1, 2, 3, 2, 1, 2, 3, 4, 3, 4, 5]))]; T = sum(x[1] for x in q); k_ = (t1-m(a['H02_yilanlar'])+.25)/T; B.koy('calgi', yay([(x[0], x[1]*k_, x[2]) for x in q], ses_, B.rn(), port=.035, vib=0, atak=.04, dip=.25, parlak=.9, hisir=.12, birak=.1), m(a['H02_yilanlar'])-.25, g+4.5, p, O_)
    [ses(B, tisla(h, B.rn(), b), a[q]+d, g, p, {'acik': -9}) for q, d, g, p, h, b in (('H02_yilanlar', .25, -16, -.5, 1.8, 1.2), ('H02_ibik', -.12, -13, .5, 1.3, 1.), ('H02_ibik_2', -.10, -14, -.4, 1.5, 1.12))]; vur(B, m(a['H02_ibik']), 'davul', -12, 0, .7)
    h = a['H03_karin_biter']-a['H03_karin']; ses(B, surunme(h+.35, B.rn(), 1.3), a['H03_karin']-.10, -7, 0, {'acik': -8})          # karınları üstümüzden geçer
    # dolanma: ezginin başı incecik başlar, boğulur; çember daralır
    t0, t1 = m('H03')-.05, m(a['H03_kapanir']); T = t0; i = 0; M_ = ('B2', 'C3', 'A#2', 'B2', 'D3', 'C3')
    while T < t1-.05: u = (T-t0)/(t1-t0); h = .235-.115*u; [tel(B, T, nota(M_[i % 6])+o, -15+4*u-(4 if o else 0), 'lavta', (-.35, .35)[i % 2], sus=.2) for o in (0, 12)]; i % 6 == 0 and vur(B, T, 'dum', -13+4*u, 0); T += h; i += 1
    titre(B, 'B2 F3 C4', t0, t1, -8, ((0, .25), (.55, .7), (1, 1)), birak=.05); titre(B, 'F5 F#5', m(a['H03_dolanma_1']), t1, -12.5, ((0, .1), (1, 1)), 15., birak=.03); T2 = t0; q = []
    while T2 < t1-.05: u = (T2-t0)/(t1-t0); h = .235-.115*u; q.append((nota(M_[len(q) % 6])-(12 if nota(M_[len(q) % 6]) > 47 else 0), h, -3+5*u)); T2 += h
    [B.koy('calgi', yay(q, 'pes', B.rn(), atak=.03, birak=.05, dip=.8, parlak=1., hisir=.16, vib=0), t0, -8.5, p, O_) for p in (-.35, .3)]; [vur(B, m(a[q])+.05, 'davul', g, 0, .85) for q, g in (('H03_dolanma_1', -9.5), ('H03_halka_1', -13), ('H03_halka_2', -11.5), ('H03_halka_3', -10), ('H03_halka_4', -8.5), ('H03_kapanir', -6.5))]; [tel(B, m('H03@çocuklara')+q, n, -9.5, 'lavta', .3, O_, sus=.35, v=.7) for q, n in ((0, 'F#5'), (.36, 'E5'), (.50, 'F#5'))]
    [ses(B, tisla(1.5, B.rn(), b), a[q]-.25, g, p, {'acik': -9}) for q, g, p, b in (('H03_dolanma_1', -15, .4, 1.1), ('H03_dolanma_2', -13, -.4, 1.3))]; [ses(B, surunme(h, B.rn(), k), a[q]+o, g, p, {'acik': -9}) for q, o, h, k, g, p in (('H03_dolanma_1', -.10, 1.2, 1., -12, .3), ('H03_halka_1', -.10, 1.5, 1.15, -10, -.2), ('H03_kapanir', -.75, 1.15, 1.4, -8, 0))]; ef(B, 'adim', a['H03_laokoon_kosar'], -13, -.35, .05, 1., .03, .12, hiz=1.9, yan={'acik': -8}); [ses(B, tahta(v, B.rn(), .5, 1.2), a['H03_kase']+q, g, -.4) for q, v, g in ((0, .4, -12), (.30, .3, -18), (.44, .2, -22))]
    # çocukların topu: üç kez seker; herkes kaçınca meydanda tek başına yuvarlanır. Donmanın yakaladığı şapka, sonra yere değer
    [ses(B, top_sek(B.rn()), a[f'H03_top_{i+1}'], g, -.15*i, {'acik': -10}) for i, g in enumerate((-15, -17.5, -20.5))]; ses(B, top_yuvarlanir(1.5, B.rn()), a['H04_top_yuvarlanir'], -15, -.2, {'acik': -9}); t, k = a['H05_sapka_kayar'], a['H05_sapka_yere']; ses(B, esinti(k-t, B.rn(), 350, 2600, .8), t, -19, -.1, {'oda': -12}); ses(B, alc(bez_vur(B.rn()), 1800, n=1), k, -14, -.1, {'oda': -11})
    # kaçış, fısıltı
    ef(B, 'sasma_1', a['H04_irkilir']-.12, -5, -.1, .45, 1.6, .04, .4, yan={'acik': -7}); ZA = [a[q] for q in sorted(a) if q.startswith('H04_agiz')]
    for i, t in enumerate(ZA):          # yalan ağızdan ağıza: her ağızda bir nefes fısıltı, kulağa girince bir altın nokta
        p = .55-1.1*i/max(1, len(ZA)-1); ses(B, fisilti_izi(min(.62, (ZA+[t+.7])[i+1]-t-.04), B.rn()), t-.03, -4, p, {'oda': -14}); i < len(ZA)-1 and tel(B, m(t)+.34, ('E6', 'D6', 'C#6', 'B5', 'A5')[i % 5], -17, 'altin', p-.15, {'salon': -7}, sus=.1)
    t, k = a['H05_mizrak_saplanir'], a['H05_mizrak_firlar']; ses(B, esinti(t-k+.06, B.rn(), 700, 5200, .8), k-.02, -9, -.3); ef(B, 'mizrak', t, -9, -.1, .79, 2.2, .003, .5, yan={'salon': -8}); tel(B, m(t), 'A5', -12, 'altin', -.1, {'salon': -7}, sus=.3); tozu(B, m(a['H05_mizrak_toz']), n=5, sure=.6, g=-24)
    t = a['H04_kacis']; x = KAL('panik'); yatak(B, x, [(t-.25, 0), (t+.15, 1), (e('H04@kaçıştı$'), .7), (e('H04@Sonra')+.3, 0)], -6.5, .1, {'acik': -8}); ef(B, 'battle', t-.05, -10, .5, .0, 1.3, .02, .6, yan={'acik': -5}); ef(B, 'adim', t, -12, -.4, 0, 4.6, .05, 1., us=.2, hiz=1.7)
    yatak(B, KAL('fisilti'), [(e('H04@Sonra'), 0), (a['H04_agiz_1'], .30), (e('H04$'), .35), (e('H05')+.3, .7), (e('H05$'), .8), (D[2]+1., .8), (e('I01')+.2, 0)], -9, 0, {'acik': -10}); dem(B, 'B1 F#2', m('H04')-.2, m('H05')+.2, -18)
    # "ya haklıysa": karanlık topluluk K cümlesini söyler; üçüncü donma do#'te keser, demir çalar, müzik görüntüyü beklemeden re'yi örter
    H = Harita((0, m(D[2])-7.55*.44), (7.55, m(D[2])), (16, m(D[2])+8.45*.40)); t0 = m('H05')-.1
    konsort(B, [(t0, 'B1 F#2 B2 F#3'), (float(H(0)), 'B1 F#2 D3 B3'), (float(H(4)), 'G1 D2 D3 B3'), (float(H(6)), 'F#1 C#2 A#2 C#4'), (float(H(8)), 'B1 F#2 D3 B3'), (float(H(17)), None)], -11, 2, O_, parlak=.5, birak=1.6); yay_ezgi(B, ezgi('K'), H, -8, 'tenor', -.1, O_, vib=14, kabar=.4, parlak=.75, kisi=3, bag=.6); tel_ezgi(B, ezgi('K'), H, -13, 'lavta', .25, O_, sus=2.)
def sove_centigi(r, i=0):
    """küçük taşla söveye tek çentik: .17 sn'lik kuru kazıma. Maden yok, demirle karışmaz"""
    n = int(.24*SR); t = np.arange(n)/SR; z = hizla(kayit('tas', 0., 200.)[int((.4+.9*i)*SR):], 1.7)[:n]; y = bant(z, 1000, 5400, n=1); y = y/y.std()+.5*bant(r.standard_normal(n), 1600, 5000, n=1)*3.; y = y*np.interp(t, [0, .010, .09, .17, .24], [0, 1, .75, .35, 0])*np.clip(.7+.6*yavas(r, n, 45, SR), .1, 1.5); return uclar(y, .001, .03)*db(REF-gur(y))
def alay_esl(B, c, t, u0=0, u1=16, g=0., alkisli=False):
    """şarkının altındaki yürüyüş: çerçeve davul ve boş beşli lavta; çocukların fa#'i iki perde arasında olduğu için üçlü çalınmaz. t: cümlenin ilk vuruşu (müzik zamanı)"""
    H = cocuk_H(c, t); kap = c % 2 == 1
    for u in range(int(np.ceil(u0)), int(np.ceil(u1))):
        x = float(H(u))
        if u in (0, 4, 8, 12): vur(B, x, 'dum', -11+g-(0 if u in (0, 8) else 3), -.05)
        if u in (2, 6, 10, 14, 7, 15): vur(B, x, 'tek', -16+g-(0 if u < 15 and u != 7 else 3), .1)
        if alkisli and u in (2, 6, 10, 14): vur(B, x, 'alkis', -12+g, 0)
        if u in (0, 6, 8, 12): [tel(B, x+i*.011, n, -13+g-(0 if u in (0, 8) else 2), 'lavta', -.35+.1*i, {'acik': -11}, sus=.4) for i, n in enumerate(('D3 A3 D4 A4' if u == 0 else 'A2 E3 A3 E4' if u == 6 or not kap else 'G2 D3 G3 D4' if u == 8 else 'B2 F#3 B3').split())]
@bolum('I', 'I01', 'J01')
def b_I(B):
    """eşik: hep fonda duyulan ezgi çocukların ağzında. 1) kesilir, geç döner 2) kesilir, çabuk döner 3) susmaz 4) yükselir"""
    a = AN; r = B.r; Y = {'acik': -11}; k = KAL('soz')
    yatak(B, k, [(e('I01')-.2, .35), (a['I01_at_carpar'], .5), (a['I01_at_carpar']+.3, 1), (e('I01@Düşmanın'), .5), (a['I01_cokus_3'], .8), (e('I02'), .7), (a['I03_at_durur'], .75), (a['I03_at_durur']+.12, .0), (a['I05_cekerler'], .0), (a['I05_cekerler']+.6, .5), (a['I05_at_durur'], .5), (a['I05_at_durur']+.1, .06), (a['I06_sarki_cabuk_baslar'], .08), (a['I06_sarki_cabuk_baslar']+.5, .5), (a['I06_cekerler']+.5, .6), (a['I08_sarki_yukselir'], .7), (a['I08_sarki_yukselir']+.5, 1), (e('J01'), .9), (e('J01')+3, .0)], -11, 0, Y)
    # "Şarkı kesildi": dünya susar ama hava durmaz (donmalardaki kör sessizlikten farkı bu): uzakta belli belirsiz rüzgâr
    yatak(B, dongule(kayit('ruzgar', .5, 120.), 1.), [(a['I03_at_durur']+.2, 0), (a['I03_at_durur']+1.2, 1), (a['I05_cekerler'], 1), (a['I05_cekerler']+.4, 0)], -26)
    # at kapıya çarpar; tuğlalar; duvar iner
    t = a['I01_at_carpar']; ses(B, tahta(1., B.rn(), 2.6), t, -5, 0, {'karin': -7, 'acik': -8}); vur(B, m(t), 'davul', -11, 0, .8); ses(B, kapi_gicir(.9, B.rn(), (.5, .7), (0, .1)), t+.12, -14, 0, {'acik': -8}); dem(B, 'B1 F#2', m('I01')-.2, m(a['I01_cokus_3']), -17)
    t = a['I01_ikinci_asilma']; ses(B, kapi_gicir(.6, B.rn(), (.5, .7), (0, .05)), t-.16, -13, .1, {'acik': -8}); ses(B, tahta(.8, B.rn(), 2.4), t, -8, 0, {'karin': -8, 'acik': -9}); vur(B, m(t), 'davul', -15, 0, .7)          # bir daha asılırlar
    [ses(B, uclar(tel_ses(nota('B5'), 'altin', .6, i % 3)[:int(.07*SR)], .0005, .04), a[f'I01_centik_{i+1}'], -14, .3, {'salon': -10}) for i in range(10)]          # surdaki on çentik bir an yeniden parlar
    # "kendi elleriyle": önce tek tek tuğlalar, sonra koca parçalar, sonunda duvar
    TU, CO = [[a[q] for q in sorted(a) if q.startswith(k_)] for k_ in ('I01_tugla', 'I01_cokus')]; [ses(B, tas_kop(B.rn(), .9), t-.10, -12+.4*i, (.45, 0, .1, -.4, -.45, .05, .2, -.5)[i % 8], {'acik': -7}) for i, t in enumerate(TU)]
    for i, t in enumerate(CO): ses(B, tas_kop(B.rn(), 1.1+.16*i), t-.10, -8+.6*min(i, 4), (.3, 0, -.3, .3, 0, .4)[i % 6], {'acik': -7}); vur(B, m(t), 'davul' if i >= 2 else 'dum', -13+min(i, 4), 0, .8)
    t = CO[len(CO)//2]; ef(B, 'yikim_1', t-.04, -5, 0, 0, 3., .003, .8, yan={'acik': -6}); ef(B, 'tas', t+.35, -14, .4, 2., 5., .2, 1., yan={'acik': -8}); ses(B, cirpinti(1.8, B.rn(), 26)*.10, t+.7, 0, -.2, Y)
    x = alc(kayit('borazan'), 1500, n=1); ses(B, uclar(x, .03, .3)*db(REF-gur(x)), a['I02_borazan'], -22, .5, {'acik': 0}, -6)          # surların ardından, çok uzaktan
    for q, p in (('I02_tekerlek_1', -.3), ('I02_tekerlek_2', .3)): ses(B, tahta(.9, B.rn(), 1.5), a[q], -7, p, Y); vur(B, m(a[q]), 'dum', -11, p, .7); ses(B, tahta(.6, B.rn(), .8), a[q]+.17, -14, p, Y)
    h = a['I02_ip']-a['I02_kement']; ses(B, esinti(h, B.rn(), 500, 3800, .8), a['I02_kement'], -11, .2); ses(B, kapi_gicir(.7, B.rn(), (.75, 1.05), (0, .1)), a['I02_ip']-.02, -12, .2, Y); ses(B, tahta(.4, B.rn(), .8, .6), a['I02_ip'], -14, .2, Y)
    t = m(a['I02_dokunus']); [tel(B, t+i*.05, n, -9-.7*i, 'altin', -.5+.25*i, {'salon': -6}) for i, n in enumerate(('D5', 'F#5', 'A5', 'D6', 'F#6'))]          # ipe değen parmak: altın bütün ip boyunca koşar
    ses(B, kapi_gicir(.34, B.rn(), (1.05, 1.35), (0, .02)), a['I02_asilir']-.05, -8, -.1, Y); [ses(B, soluk(B.rn()), a[f'I04_agiz_{i+1}'], -23-.6*i, (-.5, .3, 0, .55, -.25)[i], {'oda': -14}) for i in range(5)]; ses(B, yaprak(B.rn()), a['I06_celenk']-.04, -10, -.1, {'oda': -14})          # ipe asılır; susan ağızlar tek tek; çelenk gözüne iner
    # tekerlekler: her çekişte yürür, her duruşta tok diye durur
    for t0, t1, g, tok in ((a['I02_tekerlek_doner'], a['I03_at_durur'], -13, -6), (a['I05_cekerler'], a['I05_at_durur'], -11, -8), (a['I06_cekerler'], a['I06_at_durur'], -12.5, -11), (a['I07_cekerler'], a['I07_at_durur'], -13, -13), (a['I08_cekerler'], e('J01')+3.5, -14, None)):
        h = t1-t0; y = araba(h+.05, B.rn(), .95, h if tok else None); y = zarfla(y, [(0, 0), (min(.45, h*.3), 1), (max(h*.5, h-1.5), 1), (h+.05, 1 if tok else 0)]); ses(B, y, t0, g, -.1, Y); ses(B, kapi_gicir(.75, B.rn(), (.75, 1.05), (0, .05)), t0-.18, -12, .3, Y); ses(B, tahta(.5, B.rn(), 1.2), t0, -10, .3, Y)
        if tok: ses(B, tahta(.9, B.rn(), 2.2), t1-.01, tok, 0, {'karin': -8, 'acik': -10}); ses(B, kapi_gicir(.35, B.rn(), (.6, .9), (0, .02)), t1+.03, tok-10, 0, Y)          # her duruş bir öncekinden kısa ve hafif
    BO = [a[f'I08_boru_{i+1}'] for i in range(3)]; [ses(B, (lambda x: uclar(x, .02, .12)*db(REF-gur(x)))(alc(kayit('borazan')[int(b0*SR):int((b0+h)*SR)], 1500, n=1)), t, -21, .5, {'acik': 0}, -6) for t, b0, h in ((BO[0], .03, max(.14, BO[1]-BO[0]-.02)), (BO[1], .62, max(.18, BO[2]-BO[1]-.02)), (BO[2], 1.99, 1.30))]          # borazanlar kadrajda yok: şehrin içinden, çok uzaktan
    # her duruşta çocuk söveye bir çentik atar: küçük taşla kazıma. Dördüncüden sonra teker eşiği yoklar, taşa çıkar, geçer
    [ses(B, sove_centigi(B.rn(), i), a[f'I_centik_{i+1}'], g, .25, {'acik': -14}) for i, g in enumerate((-13, -14, -15, -16))]
    t = a['I08_yoklar']; [ses(B, tahta(.7, B.rn(), 2.), t+q, g, 0, {'karin': -9, 'acik': -10}) for q, g in ((0., -13), (.62, -12))]; t = a['I08_esige_cikar']; ses(B, tahta(1., B.rn(), 2.8), t, -7, 0, {'karin': -8, 'acik': -8}); ses(B, uclar(alc(kazma(B.rn(), 0., .8), 1800, n=1), .0005, .08), t, -11, 0, {'acik': -9}); vur(B, m(t), 'davul', -12, 0, .8)
    # giriş: lavta ezgiyi son kez tek başına söyler, sonra çocuklar alır
    s0 = m(a['I02_sarki_baslar']); H = Harita((0, s0-16*.234), (16, s0)); tel_ezgi(B, ezgi('K'), H, -7.5, 'lavta', -.1, Y, sus=1.2); [vur(B, float(H(u)), 'dum' if u % 8 == 0 else 'tek', -13 if u % 8 == 0 else -17, 0) for u in (0, 2, 4, 6, 8, 10, 12, 14)]; [tel(B, float(H(u))+i*.011, n, -14, 'lavta', -.3, Y, sus=.4) for u, L in ((0, 'D3 A3 D4'), (6, 'A2 E3 A3'), (8, 'G2 D3 G3'), (12, 'A2 E3 A3')) for i, n in enumerate(L.split())]
    def soyler(c, t, g, u0=0., u1=16., kes=.14, pan=0., yan=None, son_c=None): x, on = cocuk(c, u0, u1, .03, kes, son_c=son_c); B.koy('calgi', x, t-on, g, pan, yan or {'acik': -13})
    P0 = lambda c, d: s0+P_[c][0]-P_[d][0]
    # 1. tur: iki cümle, üçüncüsü fa#'te kesilir
    g = -4.; soyler(0, s0, g, 0, 5., .07, son_c=2); alay_esl(B, 0, s0); alay_esl(B, 1, P0(1, 0)); alay_esl(B, 2, P0(2, 0), 0, 5)
    # 2. tur: ancak yeniden çekerken, çekingen; bu kez atın durması değil demirin kendisi keser (do#'te)
    t = m(a['I05_sarki_gec_baslar']); soyler(3, t, g-1.5, 0, 7.4, .07); alay_esl(B, 3, t, 2, 7.4, -2)
    # 3. tur: demirden 0,8 saniye sonra; üçüncü demirin üstünden susmadan geçer
    t = m(a['I06_sarki_cabuk_baslar']); t4 = m(a['I08_sarki_yukselir']); t2 = max(t+P_[3][0]-P_[2][0]-.12, t4-(P_[1][14]-P_[1][0])-.10); soyler(2, t, g+.5); soyler(1, t2, g+.5); alay_esl(B, 2, t, g=.5); alay_esl(B, 1, t2, 0, 13, .5)
    # 4. tur: iki kat çocuk, arkalarında büyükler, alkış, kaval
    for j, (c, d) in enumerate(((0, 2), (3, 1))):
        t = t4 if j == 0 else t4+P_[1][0]-P_[0][0]-.05; soyler(c, t, g+4.5, pan=-.15); soyler(d, t+.015, g+3., pan=.2); alay_esl(B, c, t, g=3.5, alkisli=True); H = cocuk_H(c, t); L = ezgi('AK'[j]); kaval_ezgi(B, [(b, q, n+12) for b, q, n in L], H, -8, .3, Y); tel_ezgi(B, [(b, q, n+12) for b, q, n in L], H, -9, 'lavta', -.3, Y, sus=1.)
        t0, S_ = soz(L, H, kabart=.5); S_ = [(q[0], q[1], q[2] if len(q) > 2 else 0, 'y' if i % 3 == 1 else 'a') for i, q in enumerate(S_)]
        for tur, ok, n, g_ in (('erkek', -12, 7, -12), ('kadin', 0, 6, -13)): x = sakla(f'koro_{tur}_{j}_{hashlib.md5(repr([(round(q[1], 2)) for q in S_]).encode()).hexdigest()[:6]}', lambda: soyle([(q[0]+ok if q[0] else None, *q[1:]) for q in S_], tur, n, np.random.default_rng(j+3), zor=.75, akort=32, dagil=.045, oynak=3.2, egim=1.3, soluk=.06, vib=10), soyle, CL._sarkici, (tur, ok, n, j)); B.koy('calgi', x, t0-SOYLE_ON, g_, 0, {'acik': -9})
    BOG = a['I08_kulak_kapanir'], a['I08_kulak_acilir']; co = KAL('cosku'); yatak(B, co, [(a['I08_sarki_yukselir']-.1, 0), (a['I08_sarki_yukselir']+.5, .8), (e('I08$'), .9), (e('I08$')+1.4, 1), (e('J01')+1.5, 0)], -8, 0, Y)
    # gözünü sımsıkı yumar, ipe asılıp bağırarak söyler: kalabalık geri çekilir, önde yalnız onun sesi (ezginin K cümlesi); savrulmayla açılır
    bogukla(B, *BOG, fc=1500., g=-3.); H = cocuk_H(3, t4+P_[1][0]-P_[0][0]-.05); L = [q for q in ezgi('K', 0, 8) if m(a['I08_cocuk_soyler'])-.05 < float(H(q[0])) < m(BOG[1])-.10]
    if L: t0, S_ = soz(L, H, m(BOG[1])+.02, kabart=.5); x = soyle([(q[0], q[1], q[2] if len(q) > 2 else 0, 'a') for q in S_], 'cocuk', 1, np.random.default_rng(12), zor=.62, akort=16, dagil=0., oynak=3., egim=1.35, soluk=.08, vib=7); B.koy('calgi', alc(x, 5200, n=1), t0-SOYLE_ON, -8.5, 0, {'acik': -9})
@bolum('J', 'J01', 'K01')
def b_J(B):
    a = AN; Y = {'acik': -6}; O_ = {'oda': -9, 'salon': -13}
    def uzak(c, t, g, f, son):
        x, on = cocuk(c); x = alc(x, f, n=1); x = x*db(REF-gur(x)); k = np.arange(len(x))/SR+t-on; B.koy('calgi', x*np.interp(k, [son-1.2, son], [1, 0])[:, None], t-on, g, .35, Y, -4)
    # şarkı uzaklaşır ama gece inene kadar hiç kesilmez (yangında da); ona karşı yürüyen tek ses: ezginin aynadaki tersi (fa# sol fa# sol la# | si)
    t = m(a['I08_sarki_yukselir'])+P_[1][0]-P_[0][0]-.05+P_[3][16]-P_[3][0]-.05; T0_, T1_ = t, m(a['J03_gece'])+1.3; i = 0
    while t < T1_-.8:
        c, u = (2, 3, 0, 1)[i % 4], (t-T0_)/(T1_-T0_); uzak(c, t, -9.5-6*u, 1800-900*u, T1_); [vur(B, float(cocuk_H(c, t)(v)), 'dum', -17.5-5*u, .3, yan=Y) for v in (0, 4, 8, 12) if float(cocuk_H(c, t)(v)) < T1_-.8]; t += P_[c][16]-P_[c][0]; i += 1
    AY = [(0, 3, 'F#5'), (3, 1, 'G5'), (4, 2, 'F#5'), (6, 1, 'G5'), (7, 1, 'A#5'), (8, 6, 'B5'), (16, 3, 'F#5'), (19, 1, 'G5'), (20, 2, 'F#5'), (22, 1, 'G5'), (23, 1, 'A#5'), (24, 6, 'C#6')]; H = Harita((0, m('J01@bir')), (32, m('J01$')+.35)); yay_ezgi(B, [(b, d, nota(n)) for b, d, n in AY], H, -8.5, 'tiz', -.2, O_, kisi=1, vib=30, hiz=6.1, kabar=.5, parlak=1., birak=.2); titre(B, 'F#2 C#3', m('J01@bir'), m('J02')-.02, -15, ((0, .2), (.7, .7), (1, 1)), birak=.04); titre(B, 'G3', m('J01@Olacakları'), m('J02')-.02, -18, ((0, .1), (1, 1)), birak=.04)
    [ses(B, tahta(.5, B.rn(), 1.3, .4), a[q], g, p, {'acik': -9}) for q, g, p in (('J01_omuz_1', -14, .3), ('J01_omuz_2', -13, .2), ('J01_omuz_3', -12, -.2))]; ses(B, esinti(.34, B.rn(), 900, 6000, .35), a['J01_serit']-.04, -14, .2); ef(B, 'mesale', a['J01_kiz_yanar']-.03, -11, -.2, 0, .86, .01, .05, yan={'salon': -10})          # omuzlar; adının şeridi açılır; yanından geçen kız bir an yanar
    for i in range(3): t = a[f'J01_yazi_{i+1}']; ses(B, alc(cizik(.27, B.rn()), 3800, n=1), t, -8, .1-.1*i, {'oda': -14}); ses(B, cirpinti(.30, B.rn(), 40, 700, 4200, .010)*.09, t+.30, 0, -.15-.1*i, {'oda': -14})          # siyah sözler çıkar, iki karış ötede ufalanıp düşer
    ses(B, zarfla(kapi_gicir(.6, B.rn(), (.8, 1.), (0, .03)), [(0, 0), (.15, 1), (.6, .2)]), a['J01_kapak_aralanir'], -17, .2, {'karin': -5}); ses(B, tahta(.5, B.rn(), .8), a['J01_kapak_cekilir'], -11, .2, {'karin': -4})
    # "yanacak": bir an bütün şehir alev; bıçak gibi kesilir. Şarkı hiç aksamadan sürer
    t, k_ = a['J02_yangin'], a['J02_yangin_biter']; ef(B, 'mesale', t-.04, -6, 0, 0, k_-t+.05, .004, .012); yatak(B, dongule(kayit('ates', .5, 90.), 1.), [(t-.05, 0), (t+.08, 1), (k_, 1), (k_+.012, 0)], -7); vur(B, m(t), 'davul', -10, 0, .8, {'salon': -7})
    # sözü boşa gider: tırnakları beyaz minede dört çizik bırakır
    t = a['J02_tirnak']; vur(B, m(t), 'davul', -12, 0, .7, {'salon': -7}); ses(B, tahta(.6, B.rn(), 1.1, .6), t-.01, -10, .15, {'karin': -5}); ses(B, tirnak(a['J03_tirnak_kopar']-t, B.rn()), t, -11, .15, {'karin': -8, 'acik': -12}); [ses(B, yaprak(B.rn(), h), a[q]-.03, g, p, {'oda': -14}) for q, h, g, p in (('J03_celenk', .45, -10, .1), ('J03_celenk_otekiler', .60, -15, -.2), ('J03_celenk_boyna', .40, -11, 0))]
    y = yay([('F#4', 1.2)], 'tenor', B.rn(), birak=.5, vib=0); n = len(y); ix = np.cumsum(2**(-np.clip(np.arange(n)/SR/.95, 0, 1)**1.4*14/12)); y = np.interp(ix, np.arange(n), y); B.koy('calgi', zarfla(y, [(0, 1), (1.0, .4), (1.5, 0)]), m(t)+.02, -13, .1, O_)
    yatak(B, KAL('soz'), [(e('J02$')+.9, 0), (e('J03'), .8), (e('J03$'), .5), (e('J03$')+1.5, 0)], -15, .2, Y, -3)
@bolum('K', 'K01', 'L01')
def b_K(B):
    a = AN; r = B.r; S_ = {'salon': -6}; O_ = {'oda': -8, 'salon': -13}
    yatak(B, cirpir(9, B.rn(), 6), [(e('J03$')+.2, 0), (e('K01'), 1), (D[3]+.5, .9), (e('K02'), .4), (e('K02@Gemiler'), .16), (e('K03'), 0)], -19, 0, {'acik': -10})
    # ninni: ezgi iki kat yavaş; dördüncü donma do#'te keser, demirden sonra re yükselerek gelir
    d4 = m(D[3]); u = (d4-m('K01')+.05)/7.5; H = Harita((0, d4-7.5*u), (7.5, d4), (8, d4+.20), (12, m('K02')+.75), (16, m('K02@Gemiler')-.15)); L = ezgi('K'); tel_ezgi(B, L, H, -7.5, 'lavta', .05, {'oda': -9, 'salon': -9}, sus=2.4); yay_ezgi(B, [q for q in L if q[0] < 8], H, -13, 'tenor', -.2, {'salon': -7}, vib=8, kabar=.3, parlak=.4, uc=5000, kisi=2)
    [tel(B, float(H(v)), n, -13, 'lavta', -.25, {'salon': -8}) for v, n in ((0, 'B2'), (1.5, 'F#3'), (3, 'D3'), (4, 'G2'), (5, 'D3'), (6, 'A2'), (7, 'E3'))]; konsort(B, [(float(H(0))-.3, 'B1 F#2 D3 F#3'), (float(H(4)), 'G1 D2 B2 F#3'), (float(H(6)), 'A1 E2 G2 E3'), (float(H(8)), None)], -16, 2, S_, parlak=.35, uc=4500, birak=.3)
    t = float(H(8)); t1 = m('K02@Gemiler')+.2; q = dict(kabar=.0, birak=1.6, atak=.22, parlak=.75, vib=14); [dem(B, n, t, t1, g, {'salon': -6, 'oda': -10}, **q) for n, g in (('G1', -7), ('G2', -7.5), ('D3', -7.5), ('B3', -8), ('D4', -6.5), ('F#4', -9))]; [tel(B, t+i*.03, n, -7, tur, 0, S_) for i, (n, tur) in enumerate((('G1', 'bas'), ('D4', 'lavta'), ('D5', 'altin'), ('F#5', 'altin')))]; halo(B, 'D5', t, t1, -18)
    # nöbetçinin elinden kayan mızrak: donma havada yakalar, sonra çayıra boğuk düşer, bir kez seker (maden yok)
    t, k = a['K01_mizrak_kayar'], a['K01_mizrak_duser']; ses(B, zarfla(esinti(k-t, B.rn(), 260, 2300, .97), [(0, .25), ((k-t)*.7, .5), (k-t, 1)]), t, -18, -.2, {'acik': -11}); [(ses(B, alc(tahta(.5, B.rn(), 1.25, .5), 800, n=1), k+q-.004, g, -.2, {'acik': -10}), ses(B, yaprak(B.rn(), .4), k+q, g-4, -.2, {'acik': -12})) for q, g in ((0, -12.5), (.17, -20))]
    # ay vurdukça adanın ardından direkler belirir: her birinde uzak bir gövde gıcırtısı, giderek yaklaşan davul
    for i in range(4): t = a[f'K02_direk_{i+1}']; ses(B, zarfla(kapi_gicir(.50, B.rn(), (.45, .62), (0, .03)), [(0, 0), (.12, 1), (.50, .1)]), t-.06, -19+1.2*i, (.35, .1, -.15, -.4)[i], {'salon': -4}); vur(B, m(t), 'davul', -18+1.5*i, 0, .5, {'salon': -5})
    t = a['K02_yelken']; ses(B, yelken_acilir(B.rn()), t-.10, -8.5, .1, {'salon': -8})
    # gemiler: aynı ezgi suyun üstünden, altında kürek
    yatak(B, su(), [(e('K02')-.2, 0), (e('K02@deniz'), .7), (e('K02@Gemiler'), .8), (e('K02$'), .7), (e('K03$'), .3), (e('K04')-.2, 0)], -11, 0, {'salon': -12}); H = Harita((0, m('K02@Gemiler')-.10), (8, m('K02@Aslında')), (24, m('K02$')-.10)); L = ezgi('AK', 0, 24); son = m('K02$')+.4; kaval_ezgi(B, [(b, d, n+12) for b, d, n in L], H, -8.5, .15, {'salon': -7}, vib=10, son=son, bag=.5)
    T = np.arange(m('K02@Gemiler'), m('K03')-.1, .62)
    for i, t in enumerate(T): x = i/len(T); tel(B, t, ('B1', 'F#2', 'B1', 'F#2', 'G1', 'D2', 'A1', 'E2')[i % 8], -13+3*x, 'bas', 0, O_, sus=.6); i % 2 == 0 and (vur(B, t, 'davul', -21+5*x, 0, .5, S_), ef(B, 'water', e('K02@Gemiler')+i*.62+.05, -21+2*x, .3*(-1)**(i//2), .2+.4*(i % 4), .9+.4*(i % 4), .08, .35, yan={'salon': -9}))
    titre(B, 'B2 F#3', m('K02@Gemiler'), m('K03')+.1, -17, ((0, .1), (1, .8)), yan=S_); ef(B, 'tislama', e('K02@yılanların'), -23, -.5, .2, 2.6, .5, 1., yan={'salon': -5})
    ses(B, kapi_gicir(.9, B.rn(), (.5, .7), (0, .1)), a['K02_kuleler']-.10, -8, -.3, {'salon': -6}); ef(B, 'water', a['K02_bas_gemi']-.35, -8, .2, .1, 2.4, .25, 1., yan={'salon': -8})          # kule sanılan direkler ayrılır; baş gemi önümüzden geçer
    # ateş işareti
    [ef(B, 'mesale', a[f'K03_alev_{i+1}']-.03, g, .1, 0, s, .004, c, yan={'salon': -8}) for i, (g, s, c) in enumerate(((-8, .60, .25), (-7.5, .55, .2), (-6, 2.8, 1.3)))]; t = a['K03_alev_1']; [tel(B, m(t)+q, n, -11, 'altin', p, S_) for q, n, p in ((.05, 'B4', .1), (.30, 'F#5', .2))]; dem(B, 'F#1 F#2', m('K03')-.1, m('K04')+.2, -14, S_, birak=.8); titre(B, 'C#4', m(t), m('K03$')+.5, -18, ((0, 1), (1, .1)), yan=S_)
    # sürgü: müzik yok; gerçek kayıtlardan demir çubuk (surgu_yap.py): kıpırdar, kayar, dayanır
    G_ = lambda ad: (lambda x: x*db(REF-gur(x)))(oku(f'{EFK}/surgu_{ad}.wav')); ses(B, G_('kipir'), a['K04_surgu_kipirdar']-.01, -17, .1, {'karin': -5}); t0, t1 = a['K04_surgu_kayar'], a['K04_surgu_dayanir']; x = G_('kay'); ses(B, hizla(x, len(x)/((t1-t0+.02)*SR)), t0, -13, .1, {'karin': -8}); ses(B, G_('vur'), t1-.012, -6.5, .1, {'karin': -6, 'salon': -18})
    ses(B, zarfla(kapi_gicir(1.5, B.rn(), (.5, .72), (0, .15)), [(0, 0), (.1, 1), (1., .8), (1.5, 0)]), a['K04_kapak_aralanir'], -11, 0, {'karin': -5, 'salon': -15}); ses(B, esinti(.36, B.rn(), 1200, 7000, .45), a['K05_yen']-.02, -16, .2); ses(B, tahta(.25, B.rn(), .5, 1.), a['K04_el_tutar'], -16, .1, {'karin': -6})
    tel(B, m('K05')-.35, 'F#4', -10, 'lir', 0, O_)
    # "O el benimdi": çengin iki notası, bir oktav aşağıda; üçüncüsü yine yok
    t = m(a['K06_vurus']); vur(B, t, 'davul', -9, 0, .8, {'salon': -7}); [tel(B, t+q, n, g, tur, p, S_) for q, n, g, tur, p in ((0, 'A1', -8, 'bas', 0), (.02, 'E3', -9, 'altin', -.2), (.05, 'E4', -6, 'altin', .1), (.85, 'F#1', -9, 'bas', 0), (.87, 'C#3', -10, 'altin', -.2), (.90, 'C#4', -6, 'altin', .1))]; dem(B, 'A1 E2', t, t+.9, -14, S_, atak=.1); dem(B, 'F#1 C#2', t+.85, m('L01')+.1, -14, S_, atak=.1, birak=1.)
def kiymik(r, f0, tau, n, orta=4200., kac=11):
    """porselen kıymığı: sık, birbirinden bağımsız kipler, 4-10 ms'de söner: perde değil çıt"""
    t = np.arange(n)/SR; en = r.uniform(.5, .95); F = [f for f in sorted((i*i+(j*en)**2)/(1+en*en)*f0 for i in range(1, 7) for j in range(1, 7))[:kac+4] if f < 15000]; y = np.zeros(n)
    for f in list(r.permutation(F))[:kac]: y += np.exp(-.5*(np.log2(f/orta)/1.05)**2)*r.uniform(.3, 1.)*np.sin(2*np.pi*f*r.uniform(.985, 1.015)*t+r.uniform(0, 6.3))*np.exp(-t/(tau*(4000/f)**.6*r.uniform(.6, 1.5)))
    k = r.standard_normal(n)*np.exp(-t/.0008); y = y/np.abs(y).max()+.5*yuk(k, 2200, n=1)/2.5; return y*np.minimum(1, (t+1/SR)/.00012)
def mine_kirik(r, boy=1., kum=1.):
    """mine harf kuma düşer: kuru, kırılgan bir çatlama, ardından seyrelen kıymıklar, altında tanecik tanecik akan kum"""
    n = int(.95*SR); o = np.zeros(n); t = np.arange(n)/SR; T = [0.]+list(np.sort(r.exponential(.020, int(r.integers(4, 7)))))+list(.05+np.cumsum(r.exponential(.040, int(r.integers(4, 7)))))
    for i, q in enumerate(T):
        m_ = int(.10*SR); k = int(q*SR)
        if k+m_ < n: o[k:k+m_] += (1. if i == 0 else r.uniform(.2, .7))*np.exp(-q/.11)*kiymik(r, r.uniform(1400, 3000)/boy, r.uniform(.004, .0085)*boy**.4, m_)
    y = tas_kir(r); o[:len(y)] += .8*y*np.exp(-np.arange(len(y))/SR/.06); z = np.exp(-t/(.13*boy**.5))*np.minimum(1, t/.006); k = (r.random(n) < 3000/SR*z**.7)*r.exponential(1., n)*r.choice((-1, 1), n); y = bant(k, 900, 7000, n=1)+.7*bant(k, 350, 1500, n=1)*z; o += .8*kum*y/np.abs(y).max()*z**.3
    b = bant(r.standard_normal(n), 140, 620, n=1)*np.exp(-t/.020)*np.minimum(1, t/.0012); o += .5*kum*b/np.abs(b).max(); o = o/np.abs(o).max(); return uclar(np.tanh(1.2*o), 0, .08)*db(REF-gur(o))
def yaldiz_pul(sn, r, yogun=8., egri=((0, .2), (.3, 1), (1, .15))):
    """pul pul kalkan yaldız: kâğıt inceliğinde kuru parçalar, ikişer üçer; altında süzülen toz"""
    n = int((sn+.25)*SR); o = np.zeros(n); E = np.array(egri, float); t = 0.
    while True:
        t += r.exponential(1/(yogun*max(.08, np.interp(t/sn, E[:, 0], E[:, 1])))); g = min(1.3, r.exponential(.42)); q = t
        if t >= sn: break
        for _ in range(int(r.integers(1, 5))):
            m_ = int(.05*SR); i = int(q*SR)
            if i+m_ < n: o[i:i+m_] += g*kiymik(r, r.uniform(2200, 4600), r.uniform(.0015, .005), m_, 5200.)
            q += r.exponential(.012); g *= r.uniform(.4, .9)
    tt = np.arange(n)/SR; z = np.interp(tt/sn, E[:, 0], E[:, 1])*(tt < sn+.2); y = bant((r.random(n) < 2600/SR*z)*r.exponential(1., n)*r.choice((-1, 1), n), 1600, 8000, n=1)*(.6+.4*np.clip(yavas(r, n, 7, SR), -1, 1)); o += .9*y/(np.abs(y).max()+1e-9); return uclar(o, .002, .1)*db(REF-gur(o))
@bolum('L', 'L01', 'M01')
def b_L(B):
    a = AN; S_ = {'salon': -6}; O_ = {'oda': -9, 'salon': -15}
    # üç isim yeniden: mi do# ve boğuk tel; sonra "Sinon" kayıp re'dir, filmin ilk ve tek tam kararı
    uc_serit(B, 'L01'); ses(B, esinti(.46, B.rn(), 260, 2200, .45), a['L01_arkasini_doner'], -18, .1, {'oda': -12})          # üçüncü şerit tam ortadayken arkasını döner
    for q, L in (('L01_truva', (('A2', -10, 'bas'), ('E3', -14, 'lavta'), ('E4', -6, 'lir'))), ('L01_priamos', (('F#2', -10, 'bas'), ('C#3', -14, 'lavta'), ('C#4', -6, 'lir')))): [tel(B, m(a[q])+.03*i, n, g, tur, 0, O_) for i, (n, g, tur) in enumerate(L)]
    bogul(B, m(a['L01_gizli_isim']), 'D4', -10, .1); t = m(a['L02_sinon']); konsort(B, [(m('L02')-.15, 'E2 B2 G3 D4'), (m('L02@benim')-.05, 'A1 E2 G3 C#4'), (t, 'D2 A2 F#3 D4'), (m('L03')+.2, None)], -11.5, 3, S_, parlak=.6, birak=1.4, kabar=.3); [tel(B, t+q, n, g, tur, p, S_) for q, n, g, tur, p in ((0, 'D2', -8, 'bas', 0), (0, 'D4', -4, 'lir', 0), (.01, 'A3', -11, 'lavta', -.2), (.02, 'D5', -9, 'altin', .2), (.04, 'F#5', -13, 'altin', .35), (.06, 'D6', -14, 'altin', .1))]; tozu(B, t+.1, 'D6 F#6 A6 D7', 7, 1.6, -22)
    # şerit resimden kopar, V kapanıp I olur (küçük, kuru bir mandal), sonra karanlığa çekilir
    t = a['L02_serit_kopar']; ses(B, yaldiz_pul(.40, B.rn(), 14., ((0, 1), (1, .1))), t, -18, .05, {'oda': -12}); t = a['L02_harf_kapanir']; ses(B, yumru(hizla(odun('wood_hit_05'), 1.7), 2.), t-.003, -15, .05, {'oda': -12}); tel(B, m(t), 'A5', -15, 'altin', .1, S_, sus=.4); ses(B, esinti(.55, B.rn(), 220, 1900, .7), a['L02_serit_cekilir']-.10, -19, 0, {'oda': -10})
    # herkes kendi sesiyle: rahibin koşan pesi, kralın topluluğu, Kassandra'nın aynası; genç adam anlatıcının liriyle
    H = Harita((0, m('L03')), (8, m('L03')+8*.155)); [B.koy('calgi', yay(soz(ezgi('A', 0, 8, -12), H)[1], 'pes', B.rn(), atak=.035, birak=.1, dip=.75, parlak=.9, hisir=.12, vib=0), m('L03'), -11, p, O_) for p in (-.3, .2)]; t = m('L03@kral'); konsort(B, [(t-.05, 'B1 F#2 D3 F#3'), (t+1.35, None)], -12, 2, O_, birak=.4)
    t = m('L03@Kassandra'); yay_ezgi(B, [(0, 3, nota('F#5')), (3, 1, nota('G5')), (4, 2, nota('F#5')), (6, 1, nota('G5')), (7, 1.6, nota('A#5'))], Harita((0, t), (8, t+1.75)), -11, 'tiz', -.2, O_, kisi=1, vib=30, hiz=6.1, parlak=1., birak=.2); t = m('L03@genç'); tel_ezgi(B, ezgi('A', 0, 9), Harita((0, t), (8, m('L03$')+.02)), -7, 'lir', .05, O_, sus=1.8); dem(B, 'B1 F#2', t, m('L03$'), -19, birak=.25)          # son 'mi'yi geri sarma kapar (kayitlar)
    ses(B, cizik(.34, B.rn()), a['L03_cerceve'], -18, 0, {'oda': -14})          # altın çerçeveler bir solukta çizilir
    # altın dökülür: masalın çengi aynı cümleyi söyler, notaları eksilir, akordu düşer
    H = Harita((0, m('L04')-.1), (16, m('L04@Odisseus')-.05), (32, m('L04@Kuzenimdi')-.15)); r = B.r
    for i, (b, d, n) in enumerate(ezgi('AK')):
        if i in (4, 6, 8, 10, 11, 13): tel(B, float(H(b)), 'F#4', -20, 'altin', .2, S_, sus=.05); continue
        x = tel_ses(n+12, 'altin', .5, i); k = np.cumsum(2**(-np.clip((np.arange(len(x))/SR-.18)/1.2, 0, 1)*(.25+.16*i)/12*2)); x = np.interp(k, np.arange(len(x)), x); B.koy('calgi', x, float(H(b)), -10-.25*i, .15, S_)
    ses(B, savrulan_bez(.50, B.rn(), 5., 0.), a['L04_sirtini_doner']-.04, -18, .1, {'acik': -11}); ses(B, tahta(.6, B.rn(), 1.3, .4), a['L04_onlerine'], -11, 0, {'acik': -9}); ses(B, kapi_gicir(.25, B.rn(), (1., 1.25), (0, .02)), a['L04_bilek']-.05, -18, -.1); t = a['L04_altin_dokulur']; ses(B, yaldiz_pul(2.6, B.rn(), 13., ((0, .8), (.2, 1), (1, .05))), t, -13, .1, {'salon': -9}); tozu(B, m(t)+.1, n=5, sure=1.6, g=-25); dem(B, 'B1 F#2', m('L04'), m('L04@Kuzenimdi')-.1, -17); t = m(a['L04_kuzen']); vur(B, t, 'davul', -11, 0, .7, S_); [tel(B, t+i*.03, n, -10, 'bas' if i == 0 else 'lavta', -.1, O_) for i, n in enumerate(('E2', 'B2', 'G3'))]
    [ses(B, tahta(.4, B.rn(), .95), e('L04@vardı$')+.12+q, -16+g, .1, {'karin': -2}, -5) for q, g in ((0, 0), (.21, -2))]
    # yılanlar tanrıların işiydi
    yatak(B, su(), [(e('L05')-.4, 0), (e('L05')+.6, .8), (e('L05$'), .5), (e('L06'), 0)], -11, 0, {'salon': -12}); [ses(B, tisla(h, B.rn(), b_), e('L05')+q, -20.5, p, {'salon': -7}) for q, h, b_, p in ((-.05, 1.7, 1.2, -.4), (2.1, 1.4, 1.35, .1))]; dem(B, 'B1 C3', m('L05')-.2, m('L05@Ama'), -17, S_); dem(B, 'B1 F#2', m('L05@Ama'), m('L06')+.1, -18, S_)
    # üç basamak; sonra tek viol; sonra duvar
    for q, c, g in (('L06_on_yil', 'B1 F#2 D3 B3', -12), ('L06_bin_gemi', 'E2 B2 G3 E4', -11), ('L06_asil', 'F#2 C#3 A#3 F#4', -10)): t = m(a[q]); konsort(B, [(t-.03, c), (t+1.05, None)], g, 3, O_, atak=.06, birak=.35, parlak=.8, kabar=0.); vur(B, t, 'davul', g+.5, 0, .8, S_); ses(B, kazma(B.rn(), .20, 1.1), a[q], g+(1 if q == 'L06_on_yil' else 4), .1, {'salon': -7})
    # üçü de sura çarpıp dökülür: on çentik .34 sn sonra pul pul, donanma kırılan tahta, Akhilleus kırılan mine
    [ses(B, bicak_centik(B.rn()), a['L06_on_yil']+.012*i, -19, -.3+.07*i, {'salon': -9}) for i in range(10)]; ses(B, yaldiz_pul(.75, B.rn(), 18., ((0, 1), (.4, .7), (1, 0))), a['L06_centik_dokulur'], -14, .1, {'salon': -9}); t = a['L06_bin_gemi']; ses(B, hizla(odun('wood_breaking_02'), .8), t-.002, -10, .15, {'salon': -8}); ses(B, yaldiz_pul(.9, B.rn(), 16., ((0, 1), (1, 0))), t+.10, -15, .15, {'salon': -9}); t = a['L06_asil']; ses(B, mine_kirik(B.rn(), 1.35, .4), t-.002, -9, .15, {'salon': -8}); ses(B, yaldiz_pul(1.0, B.rn(), 18., ((0, 1), (1, 0))), t+.12, -14, .15, {'salon': -9})
    t0, t1 = m('L06@Ben')-.05, m('L06$')+.02; H = Harita((0, t0), (8, t1), (16, m('M01')+.1)); yay_ezgi(B, ezgi('K', 0, 10), H, -7.5, 'tenor', -.1, {'oda': -8, 'salon': -13}, kisi=1, vib=20, kabar=.4, parlak=.9, birak=.8); ses(B, damla(B.rn()), a['L06_damla'], -10, 0, {'salon': -4}); [tel(B, m(a['L06_damla'])+.02+i*.06, n, -13-i, 'altin', (-.1, .3, -.5)[i], S_) for i, n in enumerate(('B4', 'D5', 'F#5'))]          # F11'deki damlanın aynısı
    ses(B, tas_kop(B.rn(), 1.), a['L06_duvar']-.10, -9, -.2, {'salon': -9}); ses(B, tas_kop(B.rn(), 1.6), a['L06_duvar_2']-.10, -6, .1, {'salon': -8}); ses(B, tas_kop(B.rn(), 1.7), a['L06_duvar_3']-.10, -4, .3, {'salon': -8}); ef(B, 'yikim_1', a['L06_duvar_2']-.04, -6.5, 0, 0, 3., .003, .9, yan={'salon': -7}); [vur(B, m(a[q]), 'davul', g, 0, .9, {'salon': -6}) for q, g in (('L06_duvar', -13), ('L06_duvar_2', -8.5), ('L06_duvar_3', -7.))]; vur(B, m(a['L06_ata_kesme']), 'dum', -15, 0, .35, {'oda': -10})          # atın gözüne kesme: açılıştakinin aynısı
    konsort(B, [(t1, 'B1 F#2 D3 D4'), (m('M01')-.25, None)], -10, 3, S_, atak=.12, birak=1., kabar=.0)
@bolum('M', 'M01', 'N01')
def b_M(B):
    a = AN; S_ = {'salon': -6}; O_ = {'oda': -9, 'salon': -15}
    dem(B, 'B1 F#2', m('M01')-.1, m('M01@Sen')-.08, -16.5, birak=.12, atak=.6)
    # karanlıkta dört dik levha yukarıdan ve aşağıdan ekrana çakılır: ağır, tok
    for i in range(4): t = a[f'M02_levha_{i+1}']; p = -.6+.4*i; ses(B, tahta(1., B.rn(), 1.45+.15*i, 1.05), t-.004, -6.5+(1.5 if i == 3 else 0), p, {'karin': -8, 'oda': -14}); ses(B, yumru(uclar(egim(alc(kazma(B.rn(), 0., 1.05), 4200, n=1), .5), .0005, .05)), t, -10, p, {'oda': -13}); vur(B, m(t), 'davul', -14+(3 if i == 3 else 0), p*.5, .8, {'oda': -12})
    # "o demir sesini dört kez duydu": her demirde atın yanağına bir çentik; aynı demir, uzaktan ve boğuk
    Q_ = [alc(oku(f'{EFK}/silah_{i+1}.wav')[:, None], 2200, n=1)[:, 0] for i in range(4)]; [ses(B, Q_[i], a[f'M01_halka_{i+1}'], -17-1.3*i, .36-.24*i, {'karin': -5, 'salon': -13}) for i in range(4)]; [ses(B, kazma(B.rn(), .06, 2.5), a[f'M01_halka_{i+1}']+.012, -17.5, .30-.2*i, {'oda': -16}) for i in range(4)]
    # (geri sarma ve dört tekrar: müzik yok. Bkz. geri_sar)
    dem(B, 'F#1 F#2', m('M05'), m(a['M05_kapaga_iner'])+.05, -18, birak=.15); t = a['M05_kapaga_iner']; [ses(B, tahta(v, B.rn(), b, .9), t+q, g, p, {'karin': -7, 'oda': -13}) for q, v, b, g, p in ((.17, .4, .85, -15, -.3), (.26, .45, .95, -13.5, .2), (.36, .5, .9, -13, -.1), (.47, .7, 1.25, -10, .05))]          # levhalar kapağın tahtalarına oturur
    t = a['M05_kapak_aralanir']; ses(B, zarfla(kapi_gicir(.75, B.rn(), (.55, .75), (0, .05)), [(0, .3), (.1, 1), (.75, .4)]), t+.02, -13, 0, {'karin': -5, 'oda': -12}); [tel(B, m(a[f'M05_levha_{i+1}']), 'D5', -15, 'altin', -.45+.3*i, O_, sus=.12) for i in range(4)]
    # altın masal bir an döner; ip kopunca çeng de kopar. Gemiler donar, deniz susar: üç saniye kimse konuşmaz, yalnız yaldızın dökülüşü zar zor duyulur
    s = m(a['M06_ip_kopar']); H = Harita((0, m(a['M06_masal_doner'])), (10, s)); tel_ezgi(B, [(b, d, n+12) for b, d, n in ezgi('C', 0, 12)], H, -9, 'altin', .1, S_, sus=1.6, son=s); [tel(B, float(H(u)), n, -13, 'altin', p, S_, sus=1.6) for u, n, p in ((0, 'E3', -.3), (2, 'B3', -.1), (4, 'G3', -.2), (6, 'B2', -.3), (8, 'A2', -.3))]
    t = a['M06_ip_kopar']; ses(B, uclar(kapi_gicir(.42, B.rn(), (.9, 1.2), (0, .05)), .1, .02), t-.40, -14, .2, {'salon': -9}); ses(B, tahta(1., B.rn(), .55, 1.2), t, -9, .1, {'salon': -7}); tel(B, m(t), 'D2', -9, 'altin', 0, S_, v=.95, sus=.8)
    t, k = a['M06_gemiler'], a['M06_sessizlik']; yatak(B, su(), [(t-.15, 0), (t+.25, 1), (k-.03, 1), (k, 0)], -12); ses(B, yaldiz_pul(max(.8, a['M07_yuz_1']-a['M06_yaldiz_dokulur']-.30), B.rn(), 6.), a['M06_yaldiz_dokulur'], -25, .1, {'oda': -12})
    # "Aptal mıydın?": açılıştaki üç yüz, aynı üç ses
    uc_yuz(B, 'M07'); ses(B, esinti(.42, B.rn(), 250, 2400, .45), a['M09_kapaga']-.06, -17, 0, {'karin': -8})
    # "İkinize de ben anlattım": lirin iki notası
    t = m('M08@Onlar')-.1; konsort(B, [(t, 'G1 D2 B2 F#3'), (m('M09')-.1, 'A1 E2 G2 E3'), (m('M09$')+.45, None)], -14.5, 2, S_, parlak=.4, uc=5000, birak=.7); t = m('M09$')+.10; tel(B, t, 'E4', -7, 'lir', 0, O_); tel(B, t+.45, 'C#4', -7.5, 'lir', 0, O_)
def kule_coker(r, on=.62):
    """uzakta çöken kule: taşıyan kirişler çatlar, gövde iner (vuruş 'on' saniyesinde), moloz yuvarlanır"""
    n = int(3.6*SR); o = np.zeros(n); t = np.arange(n)/SR; k = int(on*SR); koy = lambda x, q, g: (lambda i, m_: o.__setitem__(slice(i, i+m_), o[i:i+m_]+g*x[:m_]/np.abs(x).max()))(int(q*SR), min(len(x), n-int(q*SR)))
    z = kayit('rock_crash', .25, 45.); [koy(uclar(hizla(z[int(s0*SR):int((s0+.16)*SR)], h), .0006, .09), q, g) for q, s0, h, g in ((0., .205, 1.25, .30), (.21, .445, 1.05, .36), (.38, .375, 1.4, .30), (.50, .205, .95, .40))]
    y = hizla(z[:int(2.3*SR)], .66); koy(y*np.exp(-np.arange(len(y))/SR/1.05), on, 1.); y = hizla(kayit('thunder', .1, 38.)[int(.02*SR):int(2.7*SR)], .82); koy(y*np.exp(-np.arange(len(y))/SR/.75), on, .8); y = hizla(kayit('rock_roll', .4, 90.)[int(2.6*SR):int(5.2*SR)], 1.05); koy(y*np.interp(np.arange(len(y))/SR, [0, .35, 2.4], [0, 1, .1]), on+.15, .30)
    return uclar(np.tanh(1.25*o), .002, .6)*db(REF-gur(o))
def yangin_nefesi(B):
    """N02'nin ardı: tek müzik soluğu. Pes viollerde çocukların cümlesinin sonu (fa# mi do#); "re"nin düşeceği yerde kule çöker, altında yalnız boş beşli kalır"""
    k = AN['N02_kule_vurur']; T = m(k); H = Harita((4, T-1.60), (8, T)); Q = {'salon': -7, 'oda': -11}; yay_ezgi(B, ezgi('K', 4, 8, -12), H, -10, 'pes', -.1, Q, kisi=3, vib=8, kabar=.5, parlak=.7, birak=.10); konsort(B, [(float(H(4))-.1, 'G1 D2 B2 D3'), (float(H(6)), 'F#1 C#2 A#2 E3'), (T, None)], -13.5, 2, Q, birak=.12, kabar=.4)
    for n, g in (('B1', -9), ('F#2', -9.5), ('B2', -10.5), ('F#3', -12)): dem(B, n, T+.12, m('N03')-.15, g, Q, atak=.85, birak=1.1, kabar=.5, parlak=.6, vib=9)
    ses(B, kule_coker(B.rn(), k-AN['N02_kule']), AN['N02_kule'], -6., .12, {'salon': -10}); ef(B, 'mesale', k+.20, -12, .1, 0, 1.8, .06, .8, yan={'salon': -9})
@bolum('N', 'N01', DUR)
def b_N(B):
    """müziksiz (yalnız yangında tek soluk): olan bitenin sesi. Sürgüden sonra, bitiş ekranında tek lir: ezgi do#'te kalır"""
    a = AN; r = B.r; Y = {'acik': -9}
    [ses(B, alc(tahta(.7, B.rn(), q, .4), 1500, n=1), a[k], g, 0, {'karin': -2, 'oda': -12}) for k, q, g in (('N01_durtme_1', 1., -17), ('N01_durtme_2', 1.2, -15))]; t = a['N02_kapak']; ses(B, zarfla(kapi_gicir(1.6, B.rn(), (.5, .8), (0, .1)), [(0, 0), (.1, 1), (1.6, .3)]), t-.1, -9, 0, {'karin': -5, 'salon': -13}); IN = [a[q] for q in sorted(a) if q.startswith('N02_inis')]; [ses(B, tahta(.6, B.rn(), q), t, g, p, {'acik': -8, 'karin': -10}) for t, (q, g, p) in zip(IN, ((.95, -10, -.2), (.8, -12, .15), (1.0, -11, .3), (.85, -13, -.35), (.9, -13, 0)))]; [ses(B, tahta(.3, B.rn(), q, 1.1), a[f'N01_parmak_{i+1}'], g, p, {'karin': -6, 'oda': -12}) for i, (q, g, p) in enumerate(((.5, -19, 0), (.55, -19, .05), (.5, -17, -.05), (.6, -16, .1)))]          # kapağın kenarını tutan dört parmak
    t = a['N02_kapilar']; ses(B, kapi_gicir(1.7, B.rn(), (.4, .6), (0, .15)), t-.1, -10, -.1, {'salon': -7}); ef(B, 'parmaklik', t+.15, -15, .2, 0, 1.9, .05, .3, yan={'salon': -7}); ses(B, tahta(1., B.rn(), 2.6), a['N02_kapi_acilir'], -6, 0, {'salon': -7}); ses(B, tahta(.5, B.rn(), 1.7), a['N02_icerden'], -15, -.1, {'salon': -8})
    # ordu kapıdan akar: üst üste binmiş ağır adımlar, deri ve bez (maden yok); uyuyanın yüzüne gölge düşer, gözü açılır
    t = a['N02_ordu']; k = a['N02_golge']; x = kayit('adim', .15, 60.); n = int((k-t+.10)*SR); y = sum(np.pad(hizla(x[int(q*SR):], h)[:n], (0, max(0, n-len(hizla(x[int(q*SR):], h)[:n]))))*g for q, h, g in ((.10, 1.02, 1.), (.40, .94, .9), (.72, 1.10, .8), (1.10, .98, .7), (1.45, 1.06, .7), (1.9, .90, .8))); y = alc(y, 2600, n=1); ses(B, zarfla(y*db(REF-gur(y)), [(0, 0), (.25, .8), (e('N02@uykusunda')-t, 1), (e('N02@uykusunda')-t+.08, .30), (k-t+.10, .15)]), t, -10, 0, {'salon': -8}); ses(B, esinti(.70, B.rn(), 65, 480, .40), k-.10, -13, 0, {'oda': -9}); ses(B, soluk(B.rn()), a['N02_goz'], -16, 0, {'oda': -12})
    x = alc(KAL('panik'), 1900, n=1); yatak(B, x*db(REF-gur(x)), [(e('N02@uykusunda'), 0), (e('N02@bastılar'), .9), (e('N02@bastılar$')+.5, 1), (e('N02@o'), .4), (a['N02_yangin'], .3), (e('N03')+.6, 0)], -11, 0, {'salon': -5}, -4); [ef(B, 'mesale', a[f'N02_pencere_{i+1}']-.03, g, p, 0, .34, .004, .14, yan={'salon': -7}) for i, (g, p) in enumerate(((-12, -.4), (-11, .3), (-10, -.1), (-9, .5)))]; ef(B, 'mesale', a['N02_yangin']-.03, -8, 0, 0, 2.6, .005, 1., yan={'salon': -8}); f_ = dongule(kayit('ates_yakin', 0., 100.)*.5+kayit('ates', .5, 90.)*1., 1.); yatak(B, f_, [(a['N02_yangin'], 0), (a['N02_yangin']+.5, .8), (a['N02_kule_vurur'], .85), (a['N02_kule_vurur']+.35, 1.15), (e('N03')-.25, .9), (e('N03')+.6, .3), (e('N03@Truvalılar')+.6, 0)], -8, 0, {'salon': -12})
    yangin_nefesi(B)
    ses(B, tahta(.3, B.rn(), .7, 1.1), a['N03_ip_duser'], -14, .1, {'oda': -9}); t = a['N04_isik_kesilir']; yatak(B, f_, [(e('N04@kendi')-.3, 0), (e('N04@kendi')+.3, 1), (t, 1), (t+.03, 0)], -12, 0, {'oda': -12})          # kralın ateşi bir anda kesilir
    # kralın minesi: ilk çatlak, pul pul dökülüş; asa taşa vurur, sarık düşer, iki kez seker
    ses(B, mine_kirik(B.rn(), 1.1, 0.), a['N04_catlar'], -15, .05, {'oda': -12}); ses(B, yaldiz_pul(1.5, B.rn(), 15., ((0, .5), (.25, 1), (1, .05))), a['N04_pul'], -13, .05, {'oda': -12}); t = a['N04_asa']; [ses(B, hizla(odun('wood_hit_05'), h), t+q-.003, g, .3, {'oda': -9}) for q, h, g in ((0., .74, -12), (.21, .85, -19), (.33, .95, -24))]; [ses(B, alc(bez_vur(B.rn()), 1500, n=1), a['N04_sarik']+q, g, -.1, {'oda': -10}) for q, g in ((0., -12), (.30, -18), (.60, -23))]
    t, k = a['N03_ip_gelir'], a['N03_ip']; ses(B, zarfla(gicirti(k-t+.05, ((0, 9), (.7, 16), (1, 34)), B.rn(), 1.2, .3, .9, .7), [(0, 0), (.15, .5), (k-t, 1), (k-t+.05, .4)]), t, -18, .15, {'oda': -11}); ses(B, tahta(.3, B.rn(), .7, 1.), k-.004, -14, .2, {'oda': -11}); ses(B, kapi_gicir(.6, B.rn(), (.8, 1.1), (0, .03)), k, -12, .2, {'oda': -9}); ses(B, tahta(.25, B.rn(), .6, 1.), a['N03_ip_2']-.004, -18, .2, {'oda': -11}); ses(B, kapi_gicir(.26, B.rn(), (.9, 1.15), (0, .02)), a['N03_ip_2']-.02, -16, .2, {'oda': -10})          # iki yumruk ipi getirir, çeker, bir daha sıkar
    ef(B, 'deniz', a['N04_dalga']-1.36, -11, 0, 6.6, 9.95, .8, 1.3, yan={'acik': -12}); yatak(B, su(), [(e('N04@Gövdesini')-.1, 0), (e('N04@Gövdesini')+.6, .7), (a['N04_harfler_dokulur']-.4, .5), (a['N04_harfler_dokulur']+.4, 0)], -20); ses(B, kapi_gicir(.36, B.rn(), (.9, 1.15), (0, .02)), a['N04_serit_egilir']-.03, -15, -.3, {'oda': -10})
    HA = [a[q] for q in sorted(a) if q.startswith('N04_harf_')]; [ses(B, mine_kirik(B.rn(), (1.25, .9, 1., .8, 1.05, .85, 1.3)[i % 7]), t-.002, -11.5+(1.5 if i in (0, len(HA)-1) else 0), (.2, .4, -.3, -.5, .6, 0, -.6)[i % 7], {'oda': -17}) for i, t in enumerate(HA)]          # yedi harf, görüntüde kuma değdiği anda; aralarında sessizlik
    t, k = a['N06_kapak_kapanir'], a['N06_surgu_kapanir']-.36; ses(B, zarfla(kapi_gicir(k-t, B.rn(), (.5, .75), (0, .12)), [(0, 0), (.3, .5), (k-t-.2, 1), (k-t, .5)]), t, -16, 0, {'karin': -5}); t, k = a['N05_mesale'], a['N05_ruzgar']
    # meşale yaklaşır, sözü dinler; rüzgâr alır götürür; bez kalkar, iner
    yatak(B, f_, [(t-.05, 0), (t+.55, 1), (k, 1), (k+.10, 0)], -16, -.2, {'oda': -12}); ses(B, savrulan_bez(max(.6, a['N05_bez_iner']-k), B.rn()), k, -12, .1, {'oda': -9}); [ses(B, bez_vur(B.rn()), a['N05_bez_iner']+q, g, 0, {'oda': -9}) for q, g in ((0, -14), (.33, -21))]
    t = m(a['N05_iplik']); [tel(B, t+q, n, -19-i, 'altin', -.1+.2*i, {'oda': -10}, sus=.35) for i, (q, n) in enumerate(((0., 'E6'), (.34, 'C#6')))]          # iplik son kez uzanır: mi do#
    # sessizlikte ip gıcırdar: bez takıla takıla üç kerede açılır, bir an asılı kalır, düşer
    t = a['N05_ip_gicirdar']; [ses(B, uclar(kapi_gicir(h, B.rn(), p, (0, .02)), .02, .05), t+q, g, .1, {'karin': -6, 'oda': -13}) for q, h, p, g in ((.02, .34, (.70, .85), -11), (.50, .20, (.80, .95), -11.5), (.78, .70, (.70, .90), -9.5))]; ses(B, esinti(.40, B.rn(), 250, 2600, .85), t+1.98, -17, 0, {'oda': -10}); [ses(B, bez_vur(B.rn()), a['N05_bez_duser']+q, g, 0, {'oda': -8}) for q, g in ((0, -11), (.37, -19))]
    t = a['N06_surgu_kapanir']; G_ = lambda ad: (lambda x: x*db(REF-gur(x)))(oku(f'{EFK}/surgu_{ad}.wav')); ses(B, G_('kay_kisa'), t-.34, -12, 0, {'karin': -8}); x = alc(G_('vur'), 1700, n=1); x = x+.35*bant(x, 180, 620, n=1); ses(B, x*db(REF-gur(x)), t-.012, -3., 0, {'karin': -5, 'salon': -16}); ses(B, yumru(alc(hizla(odun('wood_slam_01'), .72), 1500, n=1), 2.), t-.004, -8, 0, {'karin': -6})          # filmin son sesi: demirin parıltısı boğuk (donma imzasıyla karışmasın), tahtası tok
    H = Harita((0, m(a['son_ezgi'])), (23, m(DUR)-1.95)); tel_ezgi(B, ezgi('AK', 0, 24), H, -8, 'lir', .05, {'oda': -7, 'salon': -13}, sus=None); [tel(B, float(H(u)), n, -13, 'bas', -.2, {'oda': -9}) for u, n in ((0, 'B1'), (8, 'E2'), (16, 'B1'), (22, 'A1'))]
# ═══════════════════════════════════════════ KURULUM ═══════════════════════════════════════════
_KOD = open(__file__).read(); _UST = _KOD[:_KOD.index('# ═══════════════════════════════════════════ BÖLÜMLER')]; _ORTAK = hashlib.md5((_UST[_UST.index('CUMLE = dict('):]+_UST[_UST.index('ON, KUY'):_UST.index('class Harita')]+repr(P_)+open(f'{KOK}/calgi.py').read()).encode()).hexdigest()
_YARD = {q: globals()[q] for q in __import__('re').findall(r'^def (\w+)\(', _KOD[_KOD.index('# ═══════════════════════════════════════════ BÖLÜMLER'):], __import__('re').M) if not q.startswith('b_') and q in globals()}
def yardimcilar(f):
    """bölümün kullandığı, bu dosyada tanımlı küçük seslerin kaynak metni (onlar değişince de bölüm yeniden üretilir)"""
    import types; Q, S = [f], set()
    while Q:
        c = Q.pop(); c = getattr(c, '__wrapped__', c); c = c.__code__ if hasattr(c, '__code__') else c
        for n in c.co_names: n in _YARD and n not in S and (S.add(n), Q.append(_YARD[n]))
        Q += [k for k in c.co_consts if isinstance(k, types.CodeType)]
    return ''.join(inspect.getsource(_YARD[n]) for n in sorted(S))
def anahtar(ad):
    """bölümün kodu + kendi çevresindeki sözlerin göreli zamanı: anlatım kayınca yalnız içi değişen bölüm yeniden üretilir"""
    f, b0, b1 = SEC[ad]; t0, t1 = _t(b0), _t(b1); g = lambda t: round(t-t0, 3); yak = lambda t: t0-14 < t < t1+14
    v = [ad, g(t1), [(k, [(w, g(p), g(q)) for w, p, q in c['w']]) for k, c in Z.C.items() if yak(c['s']) or yak(c['e'])], [g(d) for d in DH if yak(d)], [(g(d), s, u) for d, s, u in zip(D, SD, SUS) if yak(d)], [(g(q['s']), g(q['son'])) for q in Z.Z['TEKRAR'].values() if yak(q['s'])], g(DUR) if yak(DUR-12) else 0, round(AN['B02_mine']-A('B01'), 3) if ad == 'E' else 0, {k: g(v) for k, v in AN.items() if k[0] == ad[0] or f"'{k}'" in inspect.getsource(f)}]
    dosya = sorted((q, os.path.getsize(f'{EFK}/{q}')) for q in os.listdir(EFK)); return hashlib.md5((_ORTAK+inspect.getsource(f)+yardimcilar(f)+json.dumps(v)+repr(dosya)).encode()).hexdigest()[:12]
yol = lambda ad: f'{ONB}/bolum_{ad}_{anahtar(ad)}'
def uret(ad):
    t = time.time(); f, b0, b1 = SEC[ad]; B = Bolum(ad, _t(b0), _t(b1)); f(B); o = B.bitir(); p = yol(ad)
    for iz, x in o.items(): np.save(f'{p}_{iz}.npy', x)
    for q in sorted((q for q in os.listdir(ONB) if q.startswith(f'bolum_{ad}_')), key=lambda q: -os.path.getmtime(f'{ONB}/{q}'))[4:]: os.remove(f'{ONB}/{q}')          # son iki hâl kalır
    return ad, round(time.time()-t, 1)
def kes_yapistir(o, x, c0, C_, S_):
    """x (c0'dan başlayan kendi zamanında, yankısıyla) -> video: C_ anlarında S_ kadar sessizlik girer (3 ms uçlar)"""
    n = len(x); K_ = [int(round((c-c0)*SR)) for c in C_]; sinir = [0]+[min(n, max(0, k)) for k in K_]+[n]; f = int(.003*SR)
    for j in range(len(sinir)-1):
        a, b = sinir[j], sinir[j+1]
        if b-a < 2*f: continue
        y = x[a:b].copy(); w = np.linspace(0, 1, f)[:, None].astype(f32)
        if j > 0 and 0 < K_[j-1] < n: y[:f] *= w
        if j < len(K_) and 0 < K_[j] < n: y[-f:] *= w[::-1]
        i = int(round(c0*SR))+a+int(round(sum(S_[:j])*SR)); s = max(0, -i); k = min(len(y), len(o)-i)
        if k > s: o[i+s:i+k] += y[s:k]
def sar(m_, T, v0, v1, tavan=4., tane=.24, duz=.8):
    """film hızla sarılır: okuma kafası T sn'de v0'dan v1'e (video sn) gider. Uçlarda sesin kendisi hızlanır ve yavaşlar (perdesi kayar, söz tersten seçilir); ortada kafa zıplar, hiçbir parça 'tavan' kattan hızlı okunmaz"""
    n = int(T*SR); w = np.sin(np.pi*(np.arange(n)+.5)/n)**.8; yon = np.sign(v1-v0); lo, hi = -4., 16.
    for _ in range(40): a = (lo+hi)/2; lo, hi = (a, hi) if np.exp(a*w).mean()*T < abs(v1-v0) else (lo, a)
    h = np.exp(a*w); p = v0+yon*np.cumsum(h)/SR; L = int(min(tane, T/2.5)*SR)//2*2; pen = .5-.5*np.cos(2*np.pi*(np.arange(L)+.5)/L); o = np.zeros((n+L, 2)); ix = np.arange(L)-L/2
    for c in range(0, n+L//2, L//2):
        k = min(c, n-1); hz_ = min(h[k], tavan); q0 = p[k]*SR+yon*hz_*ix; i0 = int(max(0, q0.min()-400)); q = m_[i0:int(q0.max())+400].astype(np.float64)
        if len(q) < 64: continue
        q = alc(q, 20500/hz_, n=4) if hz_ > 1.15 else q; J = np.clip(q0-i0, 0, len(q)-1.001); ii = J.astype(int); f = (J-ii)[:, None]; y = q[ii]*(1-f)+q[ii+1]*f; y = y*min(8., .055/(np.sqrt((y**2).mean())+1e-5))**duz*pen[:, None]; b = max(0, L//2-c); o[c-L//2+b:c-L//2+L] += y[b:]
    return uclar(np.tanh(alc(o[:n], 8000, n=1)*4)/4, .006, .012)
@functools.lru_cache(None)
def _tik():
    """çarkın dişleri: gerçek tahta vuruşları (CC0, surgu_yap.py ile aynı paket), kısa ve kuru"""
    import demir3 as D3
    L = []
    for ad, p in (('wood_hit_05', 1.15), ('wood_hit_07', 1.0), ('wood_hit_02', 1.25), ('wood_hit_09', 1.1)): x = D3.hiz(D3.ornek(ad), p)[:int(.075*SR)]; x = x*np.exp(-np.arange(len(x))/(.018*SR)); L.append(x/np.abs(x).max())
    return L
def cark(m_, T, v0, v1, adet, tavan=1.55, tane=.16, tohum=5):
    """geri sarma: filmin kendi sesi tersten ama perdesi incelmeden (tavan), üstünde dişleri hızlanıp yavaşlayan tahta çark ve altında rüzgârı. Eski hâli (yalnız hızlı sarılan ses) kör dinlemede "çizgi film" okundu"""
    r = np.random.default_rng(tohum); x0 = sar(m_, T, v0, v1); n = len(x0); x = alc(yuk(sar(m_, T, v0, v1, tavan, tane), 130, n=1), 3600, n=2); w = np.sin(np.pi*(np.arange(n)+.5)/n)**.8; q = np.cumsum(np.exp(2.1*w)); q /= q[-1]; y = np.zeros((n+int(.08*SR), 2))
    for k in range(adet):
        i = int(np.searchsorted(q, (k+.5)/adet)); s = _tik()[k % 4]*r.uniform(.6, 1.)*(.55+.45*w[min(i, n-1)]); b = r.uniform(-.35, .35); y[i:i+len(s)] += (s[:, None]*np.array((np.cos((b+1)*np.pi/4), np.sin((b+1)*np.pi/4))))[:len(y)-i]
    g = r.standard_normal(n); ru = bant(g, 180, 1500, n=1)*w**1.5; e_ = lambda a: np.sqrt((a**2).mean())+1e-9; hed = e_(x0); o = x/e_(x)*hed*.62+y[:n]/e_(y[:n])*hed*.62+np.stack([ru, np.roll(ru, 211)], 1)/e_(ru)*hed*.42; return uclar(o, .006, .02)
def geri_sar(m_):
    """"Bu video dört kez durdu": film baştaki donmaya kadar geri sarılır; 2., 3. ve 4. tekrar çalmadan önce o parça kısacık geri sarılır (s_M: tGERI) -> [(video sn, ses)]"""
    t0 = Z.video(AN['M_geri_baslar']); R = list(Z.Z['TEKRAR'].values()); L = [(t0, cark(m_, Z.video(AN['M_geri_biter'])-t0-.04, t0-.45, DV[0]-.25, 34))]
    return L+[(Z.video(q['s'])-.30, cark(m_, .28, v-.01, v-(q['e']-q['s']), 5, 1.8, .11, 6)*.8) for q, v in list(zip(R, DV))[1:]]
SAR_ = .50                                               # kayıtlardan önceki kısa geri sarma
def gergin_ip(r, f=233.):
    """gerilmiş ince ip parmakla bir kez çekilir: kısa, kuru; perdesi belli belirsiz. tepe 1"""
    n = int(.42*SR); t = np.arange(n)/SR; y = sum(a*np.sin(2*np.pi*f*k*(1+.0009*k*k)*t+r.uniform(0, 6.3))*np.exp(-t/(.12/k**.6)) for k, a in ((1, .7), (2, 1.), (3, .8), (4, .6), (5, .35), (7, .22), (9, .12)))+.5*bant(r.standard_normal(n), 1200, 5200, n=1)*np.exp(-t/.004); y = uclar(y*np.minimum(1, t/.0008), 0, .1); return y/np.abs(y).max()
def kayit_sar(m_):
    """itirafta iki eski kayıt: birincisinden önce kısacık geri sarma, aralarda ileri atlama -> [(video sn, ses)]"""
    if not KY: return []
    v = Z.video; L = [(v(KY[0]['s'])-.06-SAR_, sar(m_, SAR_, v(KY_A[0])+.10, v(KY[0]['a']-.05), 3.5, .14)*1.15)]
    x = gergin_ip(np.random.default_rng(17)); L.append((v(AN['L03_iki_kivrim']), np.stack([x+.55*np.roll(x, 140), np.roll(x, 140)*.55+x], 1)*.045))
    for j, (ad, pn) in enumerate((('L03_serit_1', .72), ('L03_serit_2', .28))): x = savrulan_bez(.36, np.random.default_rng(21+j), 6., .35); x = x/np.abs(x).max()*.055; L.append((v(AN[ad])-.03, np.stack([x*pn**.5, x*(1-pn)**.5], 1)))      # her kaydın altında şeridi açılır
    return L+[(v(p['e'])-.03, sar(m_, v(q['s'])-v(p['e'])+.02, v(p['b']), v(q['a']-.05), 3.5, .10)*.8) for p, q in zip(KY, KY[1:])]
def birlestir():
    n = int(round(VDUR*SR)); cal = np.zeros((n, 2), f32); efk = np.zeros((n, 2), f32); MC = [m(d) for d in D]
    for ad in SEC: p = yol(ad); f, b0, b1 = SEC[ad]; kes_yapistir(cal, np.load(p+'_calgi.npy'), m(b0)-ON, MC, SUS); kes_yapistir(efk, np.load(p+'_efekt.npy'), e(b0)-ON, D, SD)
    # demir: her yerde aynı ses, aynı düzey; yalnız açılıştaki dört haberci kamerayla uzaklaşır
    dm = np.zeros((n, 2), f32); h = mekan('karin'); YD = {}
    def demir_(j, disi):                             # j: aynı silahın 1..5. vuruşu (demir3.py; vuruş dosyanın DEMIR_ON sn'sinde); disi: atın dışından duyulur, tahtadan boğulur
        if (j, disi) not in YD:
            x = oku(f'{EFK}/silah_{j}.wav'); x = alc(x[:, None], 7500, n=1)[:, 0] if disi else x; x = x*db(DEMIR_G-gur(x)); y = np.zeros((len(x)+len(h), 2)); y[:len(x)] = x[:, None]*.7071
            for c in (0, 1): y[:, c] += konv(x*.7071, h[:, c], len(y))*db(-11)
            YD[(j, disi)] = y
        return YD[(j, disi)]
    ilk_ = len(ILK); don_ = [i for i, v in enumerate(DEM) if any(a <= v <= a+s for a, s in zip(DV, SD))]; tek_ = [i for i, v in enumerate(DEM) if v > DV[-1]+SD[-1]]; KIM_ = {i: 1+i % 5 for i in range(len(DEM))}; KIM_.update({0: 1}); KIM_.update({i: k+1 for k, i in enumerate(don_)}); KIM_.update({i: k+1 for k, i in enumerate(tek_)})      # geri sarmadaki dört vuruş, dört donmadakinin aynısı
    for i_, (v, t) in enumerate(zip(DEM, DH)):
        q = demir_(KIM_[i_], i_ > 0); v = v+(0, .0, .012, -.010, .016)[i_] if i_ < ilk_ else v      # dört haberci makine gibi eşit aralıklı değil
        if t in ILK[1:]: i = ILK.index(t)-1; u = i/3; q = alc(q, 7000-4200*u, n=1)*db(-1.5-2.2*i); ac_ = mekan('acik'); z = np.zeros((len(q)+int(1.2*SR), 2)); z[:len(q)] = q*db(-1.5*u); [z.__setitem__((slice(None), c), z[:, c]+konv(q.mean(1)*1.4, ac_[:, c], len(z))*db(-15+7*u)) for c in (0, 1)]; q = z
        i = int(round((v-DEMIR_ON)*SR)); k = min(len(q), n-i); dm[i:i+k] += q[:k].astype(f32)
    # demir duyulsun diye müzik ve ortam o an geri çekilir
    k = np.ones(n, f32); tt = np.arange(int(.9*SR))/SR; w = np.interp(tt, [0, .05, .34, .75, .9], [1, db(-9), db(-9), 1, 1]).astype(f32)
    for v in DEM: i = int((v-.05)*SR); i >= 0 and k.__setitem__(slice(i, i+len(w)), np.minimum(k[i:i+len(w)], w[:len(k[i:i+len(w)])]))
    cal *= k[:, None]; efk *= k[:, None]
    if KY: i, j_ = [int(q*SR) for q in (Z.video(KY[0]['s'])-.06-SAR_, Z.video(KY_A[1])-.13)]; q = int(.004*SR); w = np.ones(n, f32); w[i-q:i] = np.linspace(1, 0, q); w[i:j_] = 0; w[j_:j_+q] = np.linspace(0, 1, q); cal *= w[:, None]; efk *= w[:, None]          # kayıtlar çıplak: müzik ve kuyruğu geri sarmanın başladığı örnekte biter, sonraki sözle yeniden girer
    m_ = cal+efk+dm; vo = f'{VERI}/vo.wav'
    if os.path.exists(vo): v = oku(vo).astype(f32)[:n]; m_[:len(v)] += v[:, None]*f32(.7)
    for t0, g in geri_sar(m_)+kayit_sar(m_): i = int(round(t0*SR)); efk[i:i+len(g)] += (g[:n-i]*db(GERI_G)).astype(f32)
    del m_
    son = int(.9*SR); w = kos(son)[::-1][:, None].astype(f32); cal[-son:] *= w; efk[-son:] *= w; mu = cal+efk+dm; tp = np.abs(mu).max(); k = min(1., .84/tp); print('tepe', round(float(tp), 3), 'kazanç', round(float(k), 3))
    open(f'{CIK}/kazanc.txt', 'w').write(f'{k:.5f}')          # miks demirin düzeyini bununla geri alır
    return cal*k, (efk+dm)*k, dm*k
DEMIR_G, GERI_G, DEMIR_ON = -20., -3., .005
def main():
    A_ = sys.argv[1:]; json.dump(AN, open(ANF, 'w'), ensure_ascii=False, indent=0)
    if YEDEK: print('sahne dosyasında adı olmayan an (sözcüğe bağlı yedek kullanıldı):', YEDEK)
    if A_ == ['anlar']: print(len(AN), 'an ->', ANF); return
    t0 = time.time(); sinir = float(os.environ.get('SINIR', 1e9)); is_ = [a for a in (A_ or list(SEC)) if not os.path.exists(yol(a)+'_efekt.npy')]
    if is_:
        import concurrent.futures as cf, multiprocessing as mp
        os.environ['ISCI'] = '1'; kal = list(is_); af = f'{ONB}/an_{os.getpid()}.json'; json.dump(AN, open(af, 'w')); os.environ['AN_DOSYA'] = af
        with cf.ProcessPoolExecutor(min(2, len(is_)), mp_context=mp.get_context('spawn')) as P:
            F_ = {P.submit(uret, kal.pop(0)) for _ in range(min(2, len(kal)))}
            while F_:
                b, F_ = cf.wait(F_, return_when=cf.FIRST_COMPLETED)
                for q in b: ad, s = q.result(); print(f'{ad} {s} sn', end=' · ', flush=True); (kal and time.time()-t0 < sinir) and F_.add(P.submit(uret, kal.pop(0)))
        print(f'[{time.time()-t0:.0f} sn]'); os.remove(af); del os.environ['AN_DOSYA'], os.environ['ISCI']
        if kal: print('kalan', kal, '-> aynı komutu yeniden çalıştır'); return
    if A_: return
    c, f, d = birlestir()
    for ad, x in (('muzik_calgi', c), ('muzik_efekt', f), ('muzik_demir', d), ('muzik', c+f)): yaz(f'{CIK}/{ad}.wav', x)
    print('tamam', round(len(c)/SR, 3), 'sn', f'[{time.time()-t0:.0f} sn]')
if __name__ == '__main__': main()

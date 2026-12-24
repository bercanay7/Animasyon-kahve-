from motor import *
import s_G_el as L
kol, ark, on = L._katlar()
for ad, y in (('kol', kol), ('arka', ark), ('on', on)):
    k, R, E = y.d[0]; print(ad, R.shape, R.dtype, E.shape); a = R[..., 3] if R.shape[2] == 4 else None
    m = (R[..., 1].astype(int) > R[..., 2].astype(int)+6) & (R[..., 1].astype(int) > R[..., 0].astype(int)+6); print('  yesil oran', m.mean().round(3), 'ort BGR', R[m][:, :3].mean(0).round(1) if m.any() else None, 'E0', E[m][:, 0].mean().round(1) if m.any() else None)
    if m.any(): print('   yuzdelik G', np.percentile(R[m][:, 1], [5, 25, 50, 75, 95]))
p = parca('l_sinon_govde'); k, R, E = p.d[0]; print('govde', R.shape); h, w = R.shape[:2]; q = R[int(h*.30):int(h*.5), int(w*.35):int(w*.65)]; e = E[int(h*.30):int(h*.5), int(w*.35):int(w*.65)]
m = (e[..., 0] < 30) & (q[..., :3].astype(int).sum(2) > 40); print('mor BGR', q[m][:, :3].mean(0).round(1), np.percentile(q[m][:, 2], [5, 25, 50, 75, 95]))

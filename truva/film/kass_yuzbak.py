"""yüz tabakası: python kass_yuzbak.py cizgi|mine CIKTI ad1 ad2 ... (YER'deki pencereler, 5 birim ızgara)"""
import sys, numpy as np, cv2
YER = dict(c1=(500, 822, 580, 902), c2=(588, 828, 664, 904), c4=(486, 716, 560, 790), c5=(572, 706, 642, 776), c6=(656, 640, 736, 720), c7=(506, 600, 576, 670), c9=(710, 598, 780, 668), k1=(612, 418, 666, 472), k2=(654, 438, 708, 492), k3=(680, 412, 734, 466), k4=(708, 392, 762, 446), k7=(608, 460, 668, 520), k8=(572, 468, 632, 528), k9=(664, 478, 728, 542), k10=(706, 494, 772, 560), k11=(548, 534, 612, 598), bz1=(384, 64, 446, 126), bz2=(470, 44, 532, 106), ks=(704, 980, 804, 1080), pr=(836, 1000, 906, 1070), s1=(780, 962, 856, 1068), s2=(908, 954, 964, 1030), s3=(944, 970, 1020, 1060), s4=(1004, 972, 1056, 1044), a1=(8, 966, 88, 1056), a2=(88, 962, 158, 1052), hey=(926, 584, 1002, 670))
def tabaka(kay, o, ad, w=480, iz=True, n=4):
    A = cv2.imread(kay) if isinstance(kay, str) else kay; k = A.shape[1]/1055; T = []
    for a in ad:
        x0, y0, x1, y1 = YER[a]; z = w/max(x1-x0, y1-y0); q = A[int(y0*k):int(min(y1*k, A.shape[0])), int(max(0, x0)*k):int(min(x1*k, A.shape[1]))]; q = cv2.resize(q, None, fx=z/k, fy=z/k, interpolation=cv2.INTER_CUBIC if z > k else cv2.INTER_AREA); c = np.zeros((w, w, 3), np.uint8)+90; c[:min(w, q.shape[0]), :min(w, q.shape[1])] = q[:w, :w]
        if iz:
            for v in range(int(np.ceil(x0/5))*5, int(x1)+1, 5): X = int((v-x0)*z); cv2.line(c, (X, 0), (X, w), (255, 160, 30) if v % 10 else (230, 90, 0), 1); (v % 10 == 0) and cv2.putText(c, str(v), (X+1, 10), 0, .38, (0, 0, 230), 1)
            for v in range(int(np.ceil(y0/5))*5, int(y1)+1, 5): Y = int((v-y0)*z); cv2.line(c, (0, Y), (w, Y), (255, 160, 30) if v % 10 else (230, 90, 0), 1); (v % 10 == 0) and cv2.putText(c, str(v), (1, Y-1), 0, .38, (0, 0, 230), 1)
        cv2.putText(c, a, (6, w-8), 0, .7, (0, 140, 0), 2); T.append(c)
    while len(T) % n: T.append(np.zeros((w, w, 3), np.uint8))
    cv2.imwrite(o, np.vstack([np.hstack(T[i:i+n]) for i in range(0, len(T), n)]), [1, 90]); print(o)
if __name__ == '__main__': tabaka({'cizgi': '/tmp/claude-0/s/168265060195/scratchpad/truva/b164/cizgi4.png'}.get(sys.argv[1], sys.argv[1]), sys.argv[2], sys.argv[3:], n=3 if len(sys.argv) < 10 else 4)

"""parcalari yeniden cizer: python bak.py KLASOR ISCI kare0 kare1 ..."""
import sys; from pilot import *
from multiprocessing import Pool
if __name__ == '__main__':
    k, n, J = sys.argv[1], int(sys.argv[2]), [int(x) for x in sys.argv[3:]]
    with Pool(n) as p: p.starmap(parca, [(a, a+60, f'{k}/p{a:05d}.mp4') for a in J], chunksize=1)

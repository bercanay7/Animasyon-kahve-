"""Çevrimdışı kabul testi. Geçici dosyalar çıkışta kaldırılır."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter

import numpy as np

from sahne import cached, light


def require(test, message):
    if not test:
        raise RuntimeError(message)


def experiment(root):
    calls = []
    frame = np.full((90, 160, 3), 210, dtype=np.uint8)
    still = light(frame, .5, .5, .32, .2, .75)
    require(still[45, 80, 0] > still[0, 0, 0], "E1 merkez")
    require(frame.min() == 210, "Girdi değişti")

    def batch(boost):
        rows = []
        calls.clear()
        start = perf_counter()
        for i in range(10):
            cfg = dict(size=list(frame.shape), frames=30, fps=30,
                       power=boost if i == 6 else .69, numpy=np.__version__)

            def draw(path):
                calls.append(i)
                with path.open("wb") as f:
                    for n in range(cfg["frames"]):
                        u = n / (cfg["frames"] - 1)
                        x, y = (u, .45) if i % 2 else (.67, .12 + .7 * u)
                        f.write(light(frame, x, y, .32, .22, cfg["power"]).tobytes())

            rows.append(cached(root, i, cfg, {"renderer": __file__}, draw))
        return rows, round(perf_counter() - start, 6)

    first, cold = batch(.69)
    require(calls == list(range(10)), "Soğuk çalıştırma")
    second, change = batch(1.60)
    require(calls == [6], "Yalnız 07 üretilmeliydi")
    for i, (a, b) in enumerate(zip(first, second)):
        require((a[2] != b[2]) == (i == 6), "Çıktı özeti")
        require(b[1] == ("RENDER" if i == 6 else "HIT"), "Önbellek")
    _, warm = batch(1.60)
    require(not calls, "Sıcak çalıştırma")
    second[2][0].write_bytes(b"broken")
    repaired, _ = batch(1.60)
    require(calls == [2] and repaired[2][2] == second[2][2], "Hasar onarımı")
    print(json.dumps(dict(cold_s=cold, change_s=change, warm_s=warm,
                          unchanged=9, rendered=1, warm_hits=10, repair="PASS",
                          rows=[dict(id=i+1, status=b[1], before=a[2], after=b[2])
                                 for i, (a, b) in enumerate(zip(first, second))]),
                     indent=2))


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        experiment(Path(directory))

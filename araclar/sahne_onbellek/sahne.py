"""E1 ışık alanı ve E3 tek yazarlı yerel sahne önbelleği."""
import hashlib
import json
import math
import os
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np


def light(frame, x, y, radius, ambient, power):
    """uint8 H×W×3. Merkez 0..1, yarıçap görüntü yüksekliği biriminde."""
    if frame.dtype != np.uint8 or frame.ndim != 3 or frame.shape[2] != 3:
        raise ValueError("uint8 H×W×3 bekleniyor")
    h, w = frame.shape[:2]
    if not h or not w or radius <= 0 or not all(
        math.isfinite(v) for v in (x, y, radius, ambient, power)
    ):
        raise ValueError("Geçersiz ışık parametresi")
    u = np.linspace(0, 1, w, dtype=np.float32)
    v = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    d2 = ((u - x) * w / h) ** 2 + (v - y) ** 2
    gain = ambient + power * np.exp(-d2 / radius**2)
    return (frame * np.clip(gain, 0, 1)[..., None]).astype(np.uint8)


def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def cached(root, scene_id, params, inputs, render, suffix=".bin"):
    """render(path) writes a complete file or raises. Returns (path, status, sha256)."""
    if not suffix.startswith(".") or not suffix[1:].isalnum():
        raise ValueError("Geçersiz uzantı")
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    recipe = [1, scene_id, suffix, params, digest(__file__),
              {role: digest(path) for role, path in inputs.items()}]
    data = json.dumps(recipe, sort_keys=True, allow_nan=False, separators=(",", ":"))
    key = hashlib.sha256(data.encode()).hexdigest()
    target = root / (key + suffix)
    check = root / (key + suffix + ".sha256")
    if target.is_file() and check.is_file():
        actual = digest(target)
        if actual.encode() == check.read_bytes():
            return target, "HIT", actual
    with TemporaryDirectory(dir=root) as work:
        tmp = Path(work) / ("output" + suffix)
        render(tmp)
        if not tmp.is_file() or not tmp.stat().st_size:
            raise ValueError("Boş çıktı")
        actual = digest(tmp)
        proof = Path(work) / "digest"
        proof.write_bytes(actual.encode())
        os.replace(tmp, target)
        os.replace(proof, check)
    return target, "RENDER", actual

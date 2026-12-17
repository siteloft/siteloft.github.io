"""Shared helper for cloud builds: copy bank photos into <out>/<slug>/img/a.jpg, b.jpg, c.jpg.
python3 builds/<slug>.py <out_dir> <repo_root>   (repo_root = a clone of siteloft.github.io, which holds bank/)"""
import sys, shutil, pathlib
def args():
    out = sys.argv[1] if len(sys.argv) > 1 else "site-out"
    repo = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
    return out, repo
def copy(out, repo, slug, ids):
    if not repo: return
    d = pathlib.Path(out) / slug / "img"; d.mkdir(parents=True, exist_ok=True)
    for letter, pid in zip("abc", ids):
        t = pid.rsplit("-", 1)[0]
        shutil.copy(repo / "bank" / t / f"{pid}.jpg", d / f"{letter}.jpg")

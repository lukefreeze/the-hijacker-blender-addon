"""
ai_engines/demucs/demucs_wrap.py
================================
Launches `python -m demucs ...` with its model downloads made visible to the
rack. Download progress goes to stderr as
    HJDL|<label>|<bytes done>|<bytes total>
which demucs_runner.py turns into STATUS/PROGRESS lines for the rack.

Two download routes exist, depending on the Demucs version:

* Demucs 4.1.0 and later loads weights from the Hugging Face hub. Hugging
  Face's own downloader gives the rack no progress to read, and its newer
  "xet" mode writes nothing to disk until a file is finished, so the rack
  would sit on "Loading model" for the whole download. We turn xet off (a
  normal download can be resumed and grows the file as it goes) and watch the
  files being written to report progress ourselves.
* Older Demucs, and any model not on the hub, downloads through torch.hub.
  Its downloader is swapped for the add-on's resumable one.
"""
import os
import sys
import runpy
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Must be set before huggingface_hub is imported (it reads these at import).
os.environ["HF_HUB_DISABLE_XET"] = "1"
os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")

_LABEL = "Demucs model"


def _factory(label):
    def emit(done, total):
        sys.stderr.write(f"HJDL|{label}|{int(done)}|{int(total)}\n")
        sys.stderr.flush()
    return emit


def _dir_bytes(path, skip_symlinks):
    """Total size of the files directly or indirectly inside `path`."""
    total = 0
    try:
        for root, _dirs, files in os.walk(path):
            for name in files:
                p = os.path.join(root, name)
                try:
                    if skip_symlinks and os.path.islink(p):
                        continue
                    total += os.path.getsize(p)
                except OSError:
                    pass
    except OSError:
        pass
    return total


def _has_incomplete(path):
    try:
        return any(n.endswith(".incomplete") for n in os.listdir(path))
    except OSError:
        return False


def watch_download(repo_dir, total, emit, stop, interval=0.5):
    """Report progress while a Hugging Face repo is being downloaded.

    repo_dir is the repo's folder in the hub cache. Bytes done = files still
    being written (blobs/*.incomplete) + finished files. On Linux and macOS a
    finished file is a blob that snapshots/ links to; on Windows without
    symlinks it has been moved into snapshots/, so both folders are counted
    and links are skipped to avoid counting a file twice.
    Stays silent if the model was already downloaded.
    """
    blobs = os.path.join(repo_dir, "blobs")
    snaps = os.path.join(repo_dir, "snapshots")
    started = False
    last = -1
    while not stop.is_set():
        if _has_incomplete(blobs):
            started = True
        if started:
            done = _dir_bytes(blobs, False) + _dir_bytes(snaps, True)
            done = min(done, total)
            if done != last:
                emit(done, total)
                last = done
            if done >= total and not _has_incomplete(blobs):
                return
        stop.wait(interval)


def _start_hf_progress(model_name, stop):
    """Look up the model's size on the hub, then watch its download."""
    def _run():
        try:
            from huggingface_hub import HfApi, constants
            from demucs.hf import hf_repo_name, DEFAULT_NAMESPACE
            repo = f"{DEFAULT_NAMESPACE}/{hf_repo_name(model_name)}"
            info = HfApi().model_info(repo, files_metadata=True)
            total = sum(int(s.size or 0) for s in (info.siblings or [])
                        if s.rfilename.endswith((".safetensors", ".yaml")))
            if total <= 0:
                return
            repo_dir = os.path.join(constants.HF_HUB_CACHE,
                                    "models--" + repo.replace("/", "--"))
            watch_download(repo_dir, total, _factory(_LABEL), stop)
        except Exception:
            pass        # progress is a nicety; never block separation on it

    threading.Thread(target=_run, name="HJ_hf_progress", daemon=True).start()


def _model_name(argv):
    for i, a in enumerate(argv):
        if a in ("-n", "--name") and i + 1 < len(argv):
            return argv[i + 1]
        if a.startswith("--name="):
            return a.split("=", 1)[1]
    return None


if __name__ == "__main__":
    try:
        import hj_download as hd
        hd.install_torch_hub_patch(_LABEL, emit_factory=_factory, print_done=False)
    except Exception as e:      # never block separation on the nicety
        sys.stderr.write(f"demucs_wrap: download patch skipped: {e}\n")
    _stop = threading.Event()
    _name = _model_name(sys.argv[1:])
    if _name and "/" not in _name:
        _start_hf_progress(_name, _stop)
    sys.argv = ["demucs"] + sys.argv[1:]
    try:
        runpy.run_module("demucs", run_name="__main__", alter_sys=True)
    finally:
        _stop.set()

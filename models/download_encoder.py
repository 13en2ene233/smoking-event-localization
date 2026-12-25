"""Download the official MIT-licensed frozen encoder and verify its exact SHA256."""
from pathlib import Path
import hashlib, urllib.request
url="https://huggingface.co/Xenova/clip-vit-base-patch32/resolve/main/onnx/vision_model_quantized.onnx"
expected="583fd1110a514667812fee7d684952aaf82a99b959760c8d7dca7e0ab9839299"
p=Path(__file__).resolve().parent/"vision_model_quantized.onnx"
if p.exists():
    if hashlib.sha256(p.read_bytes()).hexdigest()!=expected: raise SystemExit("Existing file hash mismatch; keep it and download to a separate directory.")
    print("Existing encoder verified.")
else:
    tmp=p.with_suffix(".download")
    if tmp.exists(): raise SystemExit("Partial download exists; use a clean directory.")
    with urllib.request.urlopen(url,timeout=120) as src,tmp.open("xb") as out:
        while chunk:=src.read(1024*1024):out.write(chunk)
    if hashlib.sha256(tmp.read_bytes()).hexdigest()!=expected:raise SystemExit("SHA256 mismatch; no model installed.")
    tmp.rename(p);print("Encoder verified.")

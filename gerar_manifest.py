from pathlib import Path
import json
PASTA = Path(__file__).parent / "imagens"
exts = {".png", ".jpg", ".jpeg", ".webp"}
def categoria(nome):
    s = nome.lower()
    if any(x in s for x in ["nissan", "silvia", "fairlady", "prius", "honda", "mercedes"]): return "JDM / CYBERPUNK"
    if any(x in s for x in ["ferrari", "porsche", "audi", "cadillac"]): return "EUROPEAN PERFORMANCE"
    if any(x in s for x in ["gmc", "troca", "f-150", "bounce", "vw", "chevy", "truck"]): return "LOWRIDER / TRUCKS"
    if "batmobile" in s: return "HERO MOMENTS"
    if any(x in s for x in ["ultra", "pass", "willy", "72", "17", "41", "65"]): return "MUSCLE / RETRÔ"
    return "TRINANES COLLECTION"
itens = []
for arq in sorted(PASTA.iterdir()):
    if arq.suffix.lower() in exts:
        itens.append({"arquivo": "imagens/" + arq.name, "categoria": categoria(arq.name), "nome": arq.stem})
(Path(__file__).parent / "manifest.js").write_text("const IMAGENS = " + json.dumps(itens, ensure_ascii=False, indent=2) + ";\n", encoding="utf-8")
print(f"Manifest atualizado com {len(itens)} imagens.")

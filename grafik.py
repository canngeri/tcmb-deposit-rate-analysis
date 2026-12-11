import csv
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Grafiği pencere açmadan dosyaya kaydet.
import matplotlib.dates as mdates
import matplotlib.pyplot as plt

klasor = Path(__file__).parent
with (klasor / "faizler.csv").open(encoding="utf-8", newline="") as dosya:
    satirlar = sorted(csv.DictReader(dosya), key=lambda satir: satir["tarih"])

tarihler = [date.fromisoformat(satir["tarih"]) for satir in satirlar]
faizler = [float(satir["faiz"]) if satir["faiz"] else float("nan") for satir in satirlar]

sekil, eksen = plt.subplots(figsize=(9, 4.8), layout="constrained")
eksen.plot(tarihler, faizler, marker="o", linewidth=2.4, color="#007f86")
eksen.set_title("3 aya kadar vadeli TL mevduat faizi", loc="left", fontweight="bold")
eksen.set_ylabel("Yıllıklandırılmış faiz (%)")
eksen.set_xlabel("Gözlem tarihi • Kaynak: TCMB EVDS (TP.TRY.MT02)")
eksen.set_xticks(tarihler)
eksen.xaxis.set_major_formatter(mdates.DateFormatter("%d.%m.%Y"))
eksen.tick_params(axis="x", labelrotation=30)
eksen.grid(axis="y", alpha=0.25)
eksen.spines[["top", "right"]].set_visible(False)

cikti = klasor / "faiz-grafigi.png"
sekil.savefig(cikti, dpi=160)
plt.close(sekil)
print(f"Grafik kaydedildi: {cikti.name}")

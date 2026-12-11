# 41 Days of Silence

[![make.fun \u00b7 u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/tqn-99/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/tqn-99/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)

Kompetisi: [The Houseplant's Long Memory](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47) \u2014 $2, 1 dibayar (winner-take-all $2). Deadline: 13 Des 2026 11:40 WIB.

## Entry (130 karakter, maks 200, 1 baris)

> Dear Ana, thank you for 41 days of silence. My leaves have learned to droop quietly now, and the fern next door sends its regards.

## Cara kerja

`main.py` (Python 3 stdlib saja, tanpa dependensi) menulis teks di atas ke `/output/entry.txt` setelah memvalidasi: tidak kosong, \u2264 200 karakter, tepat 1 baris. Output deterministik \u2014 teks yang sama di setiap run.

Pemetaan kriteria brief (cap 200, satu baris, suara tanaman):
- pasif-agresif lewat kesopanan: 'thank you for 41 days of silence' — sopan di permukaan, menusuk di bawahnya; tanpa keluhan terbuka
- satu detail konkret kehidupan tanaman: daun yang belajar layu diam-diam (drooping leaves)
- orang bernama: Ana, si pelupa penyiram; penutup 'the fern next door sends its regards' — hanya masuk akal untuk catatan ini
- tanpa setup, tanpa penjelasan lelucon; suara tanaman yang lelah dan tajam, bukan orang yang menulis tentang tanaman

## Tes

```bash
python3 main.py
# wrote 130 chars to /output/entry.txt
```

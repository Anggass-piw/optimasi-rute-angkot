# optimasi-rute-angkot

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Transportasi%20%26%20Mobilitas-6366F1?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Optimasi rute angkot (TSP) dengan algoritma genetika: order crossover, mutasi swap, dan elitisme, plus peta rute.

![Preview optimasi-rute-angkot](assets/preview.png)

## Struktur Proyek

```
optimasi-rute-angkot/
├── .gitignore
├── requirements.txt
├── data/
│   ├── od_matrix.csv
│   ├── stops.csv
├── src/
│   ├── genetic_algorithm.py
│   ├── graph_builder.py
│   ├── route_map.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/genetic_algorithm.py
python src/route_map.py
```

Peta rute tersimpan di `rute_angkot.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).

# optimasi-rute-angkot

Optimasi rute angkot (TSP) dengan algoritma genetika: order crossover, mutasi swap, dan elitisme, plus peta rute.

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

# Hamming (7,4)

Implementare în Python a codului de corectare a erorilor **Hamming (7,4)**.

## Descriere

Codul Hamming (7,4) codifică **4 biți de date** (`d1`, `d2`, `d3`, `d4`) într-un cuvânt de cod de **7 biți** prin adăugarea a **3 biți de paritate** (`p1`, `p2`, `p4`). Folosește **paritate pară** (fiecare grup de paritate conține un număr par de `1`), ceea ce permite **detectarea și corectarea erorilor de un singur bit**.

Ordinea biților (indexată de la 1):

| Poziție | Bit | Rol |
| :---: | :---: | :--- |
| 1 | `p1` | Paritate pentru pozițiile 1, 3, 5, 7 |
| 2 | `p2` | Paritate pentru pozițiile 2, 3, 6, 7 |
| 3 | `d1` | Bit de date 1 |
| 4 | `p4` | Paritate pentru pozițiile 4, 5, 6, 7 |
| 5 | `d2` | Bit de date 2 |
| 6 | `d3` | Bit de date 3 |
| 7 | `d4` | Bit de date 4 |

## Structura proiectului

- `hamming.py` — funcțiile principale (`encode`, `decode`, `flip_bit`), validarea datelor și meniul interactiv în linia de comandă.
- `test_hamming.py` — teste unitare care verifică toate cele 16 combinații de 4 biți (fără erori și cu toate erorile posibile de un bit), funcția `flip_bit` și cazurile de intrare invalidă.

## Rulare CLI interactiv

```bash
python3 hamming.py
```

Meniul oferă următoarele opțiuni:
1. Codificare 4 biți de date într-un cuvânt Hamming de 7 biți
2. Decodificare 7 biți (cu detectarea și corectarea unei erori de un bit)
3. Simularea unei erori pe un bit (pozițiile 1–7) și recuperarea datelor
4. Ieșire

## Rulare teste unitare

```bash
python3 -m unittest test_hamming.py -v
```

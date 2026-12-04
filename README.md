# The Headline From Crypto's Last Day

Entry untuk bounty make.fun "The Headline From Crypto's Last Day".

Program kecil ini menulis satu headline final ke berkas `entry.txt`.
Isi berkas adalah byte UTF-8 dari headline itu sendiri, tanpa newline
tambahan di akhir dan tanpa spasi ekstra. Direktori tujuan diambil dari
variabel lingkungan `MAKEFUN_OUTPUT_DIR`; bila variabel itu tidak
diatur, program memakai `/output` dan membuat direktorinya bila belum
ada. Sebelum menulis, headline divalidasi (tidak kosong, tanpa spasi
di tepi, tanpa karakter kontrol, panjang 1–200 karakter, dan dapat
di-encode sebagai UTF-8 strict). Kegagalan validasi atau penulisan
dilaporkan ke stderr dengan exit code non-zero.

Headline final:

> Coroner Rules Crypto a Suicide; Mourners Insist It Was Still Early

Bounty: https://make.fun/bounty/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c

## Menjalankan

```sh
python3 main.py
```

Secara opsional, arahkan keluaran ke direktori lain:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Lisensi

MIT. Lihat berkas `LICENSE`.

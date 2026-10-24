#!/usr/bin/env python3
"""Angka, rupiah, dan tanggal dalam huruf (terbilang) untuk dokumen hukum.

Pemakaian:
    python terbilang.py 1500000            -> satu juta lima ratus ribu
    python terbilang.py 12,5               -> dua belas koma lima
    python terbilang.py rp 1500000         -> Rp1.500.000,00 (satu juta lima ratus ribu rupiah)
    python terbilang.py tanggal 2026-10-24 -> Sabtu, tanggal 24 (dua puluh empat) bulan Oktober ...
"""

import datetime
import sys

_SATUAN = ["", "satu", "dua", "tiga", "empat", "lima", "enam", "tujuh",
           "delapan", "sembilan", "sepuluh", "sebelas"]
_SKALA = [(10**12, "triliun"), (10**9, "miliar"), (10**6, "juta")]

HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
         "Agustus", "September", "Oktober", "November", "Desember"]

# Kata yang hanya muncul di dalam terbilang; dipakai lint untuk mengenali "(... )" terbilang.
KATA_BILANGAN = set(_SATUAN[1:]) | {"nol", "belas", "puluh", "ratus", "ribu", "seratus",
                                    "seribu", "juta", "miliar", "triliun", "koma"}


def _t(n: int) -> str:
    if n < 12:
        return _SATUAN[n]
    if n < 20:
        return _t(n - 10) + " belas"
    if n < 100:
        return _t(n // 10) + " puluh " + _t(n % 10)
    if n < 200:
        return "seratus " + _t(n - 100)
    if n < 1000:
        return _t(n // 100) + " ratus " + _t(n % 100)
    if n < 2000:
        return "seribu " + _t(n - 1000)
    if n < 10**6:
        return _t(n // 1000) + " ribu " + _t(n % 1000)
    for besar, nama in _SKALA:
        if n >= besar:
            return _t(n // besar) + f" {nama} " + _t(n % besar)
    raise AssertionError(n)


def terbilang(n: int) -> str:
    """Bilangan bulat -> huruf. 0 -> 'nol'. Batas: < 10^15."""
    if n < 0:
        return "minus " + terbilang(-n)
    if n >= 10**15:
        raise ValueError("terlalu besar (maks. < 10^15)")
    return " ".join(_t(n).split()) or "nol"


def terbilang_teks(angka: str) -> str:
    """'1.500.000' / '12,5' / '5.000,00' (format Indonesia) -> huruf. ',00' diabaikan."""
    bulat, _, desimal = angka.strip().partition(",")
    hasil = terbilang(int(bulat.replace(".", "")))
    desimal = desimal.rstrip("0")
    if desimal:
        hasil += " koma " + " ".join(_SATUAN[int(d)] or "nol" for d in desimal)
    return hasil


def format_angka(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def rupiah(n: int) -> str:
    """5000000 -> 'Rp5.000.000,00 (lima juta rupiah)' (EYD V: tanpa titik/spasi setelah Rp)."""
    return f"Rp{format_angka(n)},00 ({terbilang(n)} rupiah)"


def tanggal_panjang(d: datetime.date) -> str:
    return f"{d.day} {BULAN[d.month - 1]} {d.year}"


def kepala_tanggal(d: datetime.date) -> str:
    """Format pembukaan akta/perjanjian/berita acara. Hari dihitung, bukan ditebak."""
    return (f"{HARI[d.weekday()]}, tanggal {d.day} ({terbilang(d.day)}) "
            f"bulan {BULAN[d.month - 1]} tahun {d.year} ({terbilang(d.year)})")


def main(argv: list[str]) -> None:
    if not argv:
        print(__doc__)
        return
    if argv[0] == "rp":
        print(rupiah(int(argv[1].replace(".", ""))))
    elif argv[0] == "tanggal":
        d = datetime.date.fromisoformat(argv[1])
        print(kepala_tanggal(d))
        print(tanggal_panjang(d))
    else:
        print(terbilang_teks(argv[0]))


if __name__ == "__main__":
    main(sys.argv[1:])

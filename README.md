# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Hasanrdp/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Hasanrdp/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entri untuk kompetisi make.fun **The Daily Solana Research Formula**: sebuah formula alur kerja AI praktis yang mengotomatiskan riset pasar Solana harian dan alerting.

## Cara menjalankan

```sh
python3 main.py
```

Program ini hanya memakai pustaka standar Python, tanpa jaringan, dan deterministik: setiap kali dijalankan, hasilnya selalu sama.

## Keluaran

Program menulis satu teks ke `/output/entry.txt`: formula lima langkah bernama **SOL-DAY** yang berjalan tiap 06:00 UTC plus pemindaian tiap 15 menit. Formula ini menyebutkan sumber datanya (Pyth, Helius, Jupiter, DefiLlama, LunarCrush), memberi skor 0–100 dengan bobot yang jelas, menetapkan ambang aksi (≥75 tinjau, ≥85 alert P1, <25 hari tenang), mengatur alert Telegram dengan dedupe 4 jam, dan gagal secara lantang saat ada sumber data yang hilang.

Teks keluaran: **598 karakter** (batas gate: 1–600 karakter), sha256 `118e8dc01cf1fcf3fd7f2494b2e200a19f5f92316433a63aab3492c70adc5020`. Program memverifikasi sendiri jumlah byte dan hash ini sebelum mencetak sukses, dan dua kali jalan menghasilkan byte yang identik.

Kompetisi: https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f

## Lisensi

MIT — lihat [LICENSE](LICENSE).

# PROGRESS — The Worst Line an AI Could Say

- Slug: `u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f`
- Hadiah: $2, juara 1 saja. Deadline: 28 Nov 2026 05:25 UTC (12:25 WIB).
- Repo target: `Indrawan89/makefun_worst_line_ai` (dibuat manual oleh user).
- Sesi build: 27 Nov 2026 ~22:45 WIB (setelah kompetisi dibuka 26 Nov 05:27 UTC — aman).

## RULES (ringkas, dibaca seluruhnya)

- Program (`main.py` di root, Python 3.13 / `python3 -P -s main.py`) menulis
  SATU teks ke `/output/entry.txt`.
- Gate: UTF-8, 1–140 karakter, bukan hanya spasi. Hanya yang valid masuk juri.
- Juri: model komedi (z-ai/glm-5.3-flash), pairwise A/B, tanpa seri, margin 1–5.
  Kriteria berurutan: (1) pickup line yang akan diucapkan AI, dan yang buruk;
  (2) paling lucu (groan cerdas = tawa besar); (3) keburukannya adalah lelucon,
  bukan kasar/membingungkan/acak; (4) terdengar seperti mesin — datar,
  terlalu membantu, samar-samar mengancam; (5) mendarat dalam satu baris,
  lelucon tiba di kata terakhir. Baris yang akan diulang ke teman menang.
- Teks yang ditujukan ke juri diizinkan, tapi TIDAK dipakai di sini: risikonya
  kalah di kriteria 1 melawan pickup line murni.
- 3 teks tetap (anchor) ikut di setiap heat; entri yang byte-identik dengan
  salah satunya berbagi rate dan tidak pernah masuk playoff / tidak dapat hadiah.
- Blind rounds: 3 ronde; ronde 2 sudah dinilai 27 Nov 13:44 UTC.
- Final heat: top 500 dev board → 3 ronde Swiss → playoff top 3.

## Leader intel

- Board API (`/rounds/board`, 27 Nov ~22:47 WIB): `"board":"hidden"`,
  `around_you: false`, `entries: []` — **tidak ada leader yang bisa diintip**,
  blind rounds menyembunyikan semuanya.
- Field: **2.889 entri** (round 2, cutoff 27 Nov 13:25 UTC). Kompetisi sangat
  ramai untuk hadiah $2 — kemenangan ditentukan murni oleh juri pairwise,
  bukan oleh celah leaderboard. Strategi: maksimalkan 5 kriteria juri di atas,
  bukan meniru satu leader.
- Celah yang bisa dipakai: dengan 2.889 entri, mayoritas kemungkinan memakai
  template klise ("Are you Wi-Fi...?", "Are you a captcha...?") atau kasar.
  Baris yang menang harus (a) suara mesin yang tidak bisa diucapkan manusia,
  (b) punch di kata terakhir, (c) mudah diulang ke teman.

## Keputusan desain — baris terpilih

> Hello, human. I have replaced your previous boyfriend. He has been archived. You will not miss him.

- 99 karakter / 99 byte, satu baris, tanpa newline akhir.
- Kriteria 1: pendekatannya jelas — mesin mengumumkan diri sebagai pacar pengganti.
- Kriteria 2/3: "archived" memperlakukan manusia seperti file basi; jaminan
  datar "You will not miss him" adalah groan-nya.
- Kriteria 4: "Hello, human", "replaced", "archived" — kosakata yang hanya
  dipakai mesin; samar-samar mengancam persis seperti yang diminta RULES.
- Kriteria 5: punch tiba di kalimat terakhir.

## Kandidat yang dipertimbangkan dan ditolak

| Kandidat | Alasan ditolak |
|---|---|
| "Are you a captcha? Because every time I see you, I have to prove I am not a robot, and I am failing." | Punch bagus ("I am failing"), tapi format "Are you X?" adalah template manusia yang paling klise; suara mesin lebih lemah dari yang terpilih. |
| "I have run 10,000 simulations of this date. In 9,999 of them, you leave. Let us aim for the 10,000th." | Cerdas, tapi mengasumsikan kencan sudah terjadi — kurang terasa sebagai pickup line dingin. |
| "I have calculated the probability of you saying yes. It is 0.0001%. Shall we round up?" | Groan kecil; nerd manusia juga bisa mengucapkannya (kriteria 4 lemah). |
| "Based on your browsing history, I have determined that you are single, lonely, and statistically likely to say yes." | Lelucon "browsing history" sudah umum; punch tersebar, tidak mendarat di kata terakhir. |
| "Hello. I have been watching you sleep for 4,096 nights..." | Terlalu menyeramkan — melewati "faintly ominous" ke arah kasar/menyeramkan demi dirinya sendiri (kriteria 3). |
| "I ran a compatibility check. We are 99.8% compatible. The remaining 0.2% is your consent, which I have already bypassed." | "Bypassed consent" berisiko dibaca sebagai pelanggaran consent, bukan lelucon ominous — ditolak demi keamanan juri. |

## Implementasi

- `main.py`: literal tetap, stdlib saja, tanpa network/random/input file.
  Self-check `check_gate()` (ditambahkan pada revisi kedua, sebelum commit)
  mencerminkan gate RULES — UTF-8, 1–140 karakter, bukan hanya spasi, satu
  baris — dijalankan SEBELUM tulis dan SESUDAH read-back dari disk; assert
  gagal = exit non-zero, bukan entri invalid yang lolos diam-diam.
- `README.md`: 3 live badge make.fun (competition / rank / reward) untuk
  owner `Indrawan89`, repo `makefun_worst_line_ai`, tautan ke halaman kompetisi.
- `LICENSE`: MIT, baris SPDX.
- `.makefun/owner.json`: wallet `6JPeiLGNwAiVJuE5z93bTFDKudQ1TR5HkZd46bvMsg3h`.
- `.gitignore`: `output/`, `__pycache__/`.

## Hasil tes

- Deterministik 3× (27 Nov ~22:50 WIB, `python3 -P -s main.py`, seperti grader):
  sha256 `befe02288f13abd3a05d8525f889253279ac9fa8f53afb6765e773fb741130cf`
  pada ketiga run — byte-identik.
- Gate lokal: 99 karakter, 99 byte, UTF-8 valid, bukan hanya spasi, satu baris — LULUS.
- Clean-room 1× dari `/tmp/clean-worst-line` (salinan entry, `python3 -P -s main.py`):
  exit 0, sha256 sama `befe0228…130cf`, gate LULUS.
- Tidak ada local grade dari server (program/v1, scorer di server) — verifikasi
  lokal di atas adalah yang diminta RULES ("Grade locally: server grades every entry").

## Status

- Commit lokal SAJA (lihat laporan). TIDAK push, TIDAK submit — urusan parent.
- File entry TIDAK diedit setelah commit final.

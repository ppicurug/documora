# Documora

Your documents, found. Arsip pribadi pegawai: scan, OCR Indonesia, cari isi,
kategori ASN, nama otomatis, pengingat masa berlaku, checklist berkas ASN +
checklist sendiri, bahasa Indonesia/English. Simpan lokal, Google Drive,
atau folder Pairthing.

Fondasi: OSS Document Scanner (MIT, ossappscollective) — kredit dipertahankan.
Repo publik ini berisi patch rebrand + workflow build; upstream tidak diubah di sini.
Secret tanda tangan tetap di GitHub Secrets, tidak ditulis di repo.

Isi dapur:
- `documora-arsip.patch` — patch di atas upstream (arsip ASN, checklist, nama Documora, bahasa ID/EN).
- `ikon/d-hijau-keluarga.png.b64` — ikon final D hijau (base64 teks; push konektor hanya UTF-8).
- `pasang-ikon.py` — generate launcher/round/shortcut/splash semua density saat build (juga tertanam di patch lewat `scripts/ci.prepare.sh`, jadi workflow lama tetap memasang ikon).
- `.github/workflows/build-documora.yml` — build Android + rilis APK langsung.

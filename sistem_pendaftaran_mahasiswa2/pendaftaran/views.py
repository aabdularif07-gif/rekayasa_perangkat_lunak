from django.shortcuts import render

# ==========================
# HOME
# ==========================

def home(request):
    return render(request, 'home.html')


# ==========================
# USER
# ==========================

def user(request):
    return render(request, 'user/index.html',)

def user_buat(request):
    return render(request, 'user/tambah.html')

def user_detail(request, id):
    return render(request, 'user/detail.html', {'id': id})

def user_edit(request, id):
    return render(request, 'user/edit.html', {'id': id})

def user_hapus(request, id):
    return render(request, 'user/hapus.html', {'id': id})


# ==========================
# SISWA
# ==========================

def panitia(request):
    return render(request, 'panitia/index.html')

def panitia_buat(request):
    return render(request, 'panitia/tambah.html')

def panitia_detail(request, id):
    return render(request, 'panitia/detail.html', {'id': id})

def panitia_edit(request, id):
    return render(request, 'panitia/edit.html', {'id': id})

def panitia_hapus(request, id):
    return render(request, 'panitia/hapus.html', {'id': id})


# ==========================
# GURU
# ==========================

def calon_mahasiswa(request):
    return render(request, 'calon_mahasiswa/index.html')

def calon_mahasiswa_buat(request):
    return render(request, 'calon_mahasiswa/tambah.html')

def calon_mahasiswa_detail(request, id):
    return render(request, 'calon_mahasiswa/detail.html', {'id': id})

def calon_mahasiswa_edit(request, id):
    return render(request, 'calon_mahasiswa/edit.html', {'id': id})

def calon_mahasiswa_hapus(request, id):
    return render(request, 'calon_mahasiswa/hapus.html', {'id': id})


# ==========================
# ADMIN
# ==========================

def admin_data(request):
    return render(request, 'admin/index.html')

def admin_buat(request):
    return render(request, 'admin/tambah.html')

def admin_detail(request, id):
    return render(request, 'admin/detail.html', {'id': id})

def admin_edit(request, id):
    return render(request, 'admin/edit.html', {'id': id})

def admin_hapus(request, id):
    return render(request, 'admin/hapus.html', {'id': id})


# ==========================
# SUPERVISOR
# ==========================

def dokumen(request):
    return render(request, 'dokumen/index.html')

def dokumen_buat(request):
    return render(request, 'dokumen/tambah.html')

def dokumen_detail(request, id):
    return render(request, 'dokumen/detail.html', {'id': id})

def dokumen_edit(request, id):
    return render(request, 'dokumen/edit.html', {'id': id})

def dokumen_hapus(request, id):
    return render(request, 'dokumen/hapus.html', {'id': id})


# ==========================
# PERUSAHAAN
# ==========================

def formulir_pendaftaran(request):
    return render(request, 'formulir_pendaftaran/index.html')

def formulir_pendaftaran_buat(request):
    return render(request, 'formulir_pendaftaran/tambah.html')

def formulir_pendaftaran_detail(request, id):
    return render(request, 'formulir_pendaftaran/detail.html', {'id': id})

def formulir_pendaftaran_edit(request, id):
    return render(request, 'formulir_pendaftaran/edit.html', {'id': id})

def formulir_pendaftaran_hapus(request, id):
    return render(request, 'formulir_pendaftaran/hapus.html', {'id': id})


# ==========================
# LOWONGAN
# ==========================

def pendaftaran(request):
    return render(request, 'pendaftaran/index.html')

def pendaftaran_buat(request):
    return render(request, 'pendaftaran/tambah.html')

def pendaftaran_detail(request, id):
    return render(request, 'pendaftaran/detail.html', {'id': id})

def pendaftaran_edit(request, id):
    return render(request, 'pendaftaran/edit.html', {'id': id})

def pendaftaran_hapus(request, id):
    return render(request, 'pendaftaran/hapus.html', {'id': id})


# ==========================
# LAMARAN
# ==========================

def pengumuman(request):
    return render(request, 'pengumuman/index.html')

def pengumuman_buat(request):
    return render(request, 'pengumuman/tambah.html')

def pengumuman_detail(request, id):
    return render(request, 'pengumuman/detail.html', {'id': id})

def pengumuman_edit(request, id):
    return render(request, 'pengumuman/edit.html', {'id': id})

def pengumuman_hapus(request, id):
    return render(request, 'pengumuman/hapus.html', {'id': id})


# ==========================
# MAGANG
# ==========================

def seleksi(request):
    return render(request, 'seleksi/index.html')

def seleksi_buat(request):
    return render(request, 'seleksi/tambah.html')

def seleksi_detail(request, id):
    return render(request, 'seleksi/detail.html', {'id': id})

def seleksi_edit(request, id):
    return render(request, 'seleksi/edit.html', {'id': id})

def seleksi_hapus(request, id):
    return render(request, 'seleksi/hapus.html', {'id': id})


# ==========================
# JURNAL
# ==========================

def status_pendaftaran(request):
    return render(request, 'status_pendaftaran/index.html')

def status_pendaftaran_buat(request):
    return render(request, 'status_pendaftaran/tambah.html')

def status_pendaftaran_detail(request, id):
    return render(request, 'status_pendaftaran/detail.html', {'id': id})

def status_pendaftaran_edit(request, id):
    return render(request, 'status_pendaftaran/edit.html', {'id': id})

def status_pendaftaran_hapus(request, id):
    return render(request, 'status_pendaftaran/hapus.html', {'id': id})


# ==========================
# LAPORAN
# ==========================

def laporan(request):
    return render(request, 'laporan/index.html')

def laporan_buat(request):
    return render(request, 'laporan/tambah.html')

def laporan_detail(request, id):
    return render(request, 'laporan/detail.html', {'id': id})

def laporan_edit(request, id):
    return render(request, 'laporan/edit.html', {'id': id})

def laporan_hapus(request, id):
    return render(request, 'laporan/hapus.html', {'id': id})


# ==========================
# NILAI
# ==========================

def veritifikasi_berkas(request):
    return render(request, 'veritifikasi_berkas/index.html')

def veritifikasi_berkas_buat(request):
    return render(request, 'veritifikasi_berkas/tambah.html')

def veritifikasi_berkas_detail(request, id):
    return render(request, 'veritifikasi_berkas/detail.html', {'id': id})

def veritifikasi_berkas_edit(request, id):
    return render(request, 'veritifikasi_berkas/edit.html', {'id': id})

def veritifikasi_berkas_hapus(request, id):
    return render(request, 'veritifikasi_berkas/hapus.html', {'id': id})


# ==========================
# NOTIFIKASI
# ==========================

def notifikasi(request):
    return render(request, 'notifikasi/index.html')

def notifikasi_buat(request):
    return render(request, 'notifikasi/tambah.html')

def notifikasi_detail(request, id):
    return render(request, 'notifikasi/detail.html', {'id': id})

def notifikasi_edit(request, id):
    return render(request, 'notifikasi/edit.html', {'id': id})

def notifikasi_hapus(request, id):
    return render(request, 'notifikasi/hapus.html', {'id': id})

# ==========================================
# ALIAS AGAR SESUAI DENGAN URLS.PY
# ==========================================

# Users
users = user
users_buat = user_buat
users_detail = user_detail
users_edit = user_edit
users_hapus = user_hapus

# Formulir
formulir = formulir_pendaftaran
formulir_buat = formulir_pendaftaran_buat
formulir_detail = formulir_pendaftaran_detail
formulir_edit = formulir_pendaftaran_edit
formulir_hapus = formulir_pendaftaran_hapus

# Verifikasi
verifikasi = veritifikasi_berkas
verifikasi_buat = veritifikasi_berkas_buat
verifikasi_detail = veritifikasi_berkas_detail
verifikasi_edit = veritifikasi_berkas_edit
verifikasi_hapus = veritifikasi_berkas_hapus

# Status
status = status_pendaftaran
status_buat = status_pendaftaran_buat
status_detail = status_pendaftaran_detail
status_edit = status_pendaftaran_edit
status_hapus = status_pendaftaran_hapus

# Admin
admin_user = admin_data
admin_user_buat = admin_buat
admin_user_detail = admin_detail
admin_user_edit = admin_edit
admin_user_hapus = admin_hapus
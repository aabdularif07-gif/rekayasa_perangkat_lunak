from django.shortcuts import render, redirect

from pendaftaran.services import UserService
from pendaftaran.services import CalonMahasiswaService
from pendaftaran.services import PendaftaranService
from pendaftaran.services import PanitiaService
from pendaftaran.services import FormulirPendaftaranService
from pendaftaran.services import DokumenPersyaratanService
from pendaftaran.services import VerifikasiBerkasService
from pendaftaran.services import PengumumanService
from pendaftaran.services import StatusPendaftaranService
from pendaftaran.services import AdminService
from pendaftaran.services import SeleksiService
from pendaftaran.services import NotifikasiService
from pendaftaran.services import LaporanService


from pendaftaran.forms import (
    UsersForm,
    CalonMahasiswaForm,
    PendaftaranForm,
    FormulirPendaftaranForm,
    DokumenPersyaratanForm,
    PanitiaForm,
    VerifikasiBerkasForm,
    SeleksiForm,
    PengumumanForm,
    StatusPendaftaranForm,
    NotifikasiForm,
    AdminForm,
    LaporanForm,
)


def home(request):
    return render(request, "home.html")

# ==========================
# USER
# ==========================

def user(request):

    data = UserService.semua()

    return render(request, "user/index.html", {
        "data": data
    })

def user_buat(request):

    form = UsersForm()

    if request.method == "POST":
        form = UsersForm(request.POST)

        if form.is_valid():
            UserService.tambah(form)
            return redirect("/user/")

    return render(request, "user/tambah.html", {
        "form": form
    })

def user_detail(request, id):

    user = UserService.detail(id)

    return render(request, "user/detail.html", {
        "user": user
    })

def user_edit(request, id):

    user = UserService.detail(id)

    form = UsersForm(instance=user)

    if request.method == "POST":
        form = UsersForm(request.POST, instance=user)

        if form.is_valid():
            UserService.edit(form)
            return redirect("/user/")

    return render(request, "user/edit.html", {
        "form": form
    })

def user_hapus(request, id):

    user = UserService.detail(id)

    if request.method == "POST":
        UserService.hapus(id)
        return redirect("/user/")

    return render(request, "user/hapus.html", {
        "user": user
    })


# ==========================
# PANITIA
# ==========================

def panitia(request):

    data = PanitiaService.semua()

    return render(request, "panitia/index.html", {
        "data": data
    })


def panitia_buat(request):

    if request.method == "POST":

        form = PanitiaForm(request.POST)

        if form.is_valid():

            PanitiaService.tambah(form)

            return redirect("/panitia/")

    else:

        form = PanitiaForm()

    return render(request, "panitia/tambah.html", {
        "form": form
    })


def panitia_detail(request, id):

    data = PanitiaService.detail(id)

    return render(request, "panitia/detail.html", {
        "data": data
    })


def panitia_edit(request, id):

    data = PanitiaService.detail(id)

    if request.method == "POST":

        form = PanitiaForm(request.POST, instance=data)

        if form.is_valid():

            PanitiaService.edit(form)

            return redirect("/panitia/")

    else:

        form = PanitiaForm(instance=data)

    return render(request, "panitia/edit.html", {
        "form": form
    })


def panitia_hapus(request, id):

    data = PanitiaService.detail(id)

    if request.method == "POST":

        PanitiaService.hapus(id)

        return redirect("/panitia/")

    return render(request, "panitia/hapus.html", {
        "data": data
    })


# ==========================
# CALON MAHASISWA
# ==========================

def calon_mahasiswa(request):

    data = CalonMahasiswaService.semua()

    return render(request, "calon_mahasiswa/index.html", {
        "data": data
    })


def calon_mahasiswa_buat(request):

    form = CalonMahasiswaForm()

    if request.method == "POST":

        form = CalonMahasiswaForm(request.POST)

        if form.is_valid():

            CalonMahasiswaService.tambah(form)

            return redirect("/calon-mahasiswa/")

    return render(request, "calon_mahasiswa/tambah.html", {
        "form": form
    })


def calon_mahasiswa_detail(request, id):

    calon = CalonMahasiswaService.detail(id)

    return render(request, "calon_mahasiswa/detail.html", {
        "calon": calon
    })


def calon_mahasiswa_edit(request, id):

    calon = CalonMahasiswaService.detail(id)

    form = CalonMahasiswaForm(instance=calon)

    if request.method == "POST":

        form = CalonMahasiswaForm(request.POST, instance=calon)

        if form.is_valid():

            CalonMahasiswaService.edit(form)

            return redirect("/calon-mahasiswa/")

    return render(request, "calon_mahasiswa/edit.html", {
        "form": form
    })


def calon_mahasiswa_hapus(request, id):

    calon = CalonMahasiswaService.detail(id)

    if request.method == "POST":

        CalonMahasiswaService.hapus(id)

        return redirect("/calon-mahasiswa/")

    return render(request, "calon_mahasiswa/hapus.html", {
        "calon": calon
    })


# ==========================
# ADMINN
# ==========================

def admin_data(request):

    data = AdminService.semua()

    return render(request, "adminn/index.html", {
        "data": data
    })


def admin_buat(request):

    if request.method == "POST":

        form = AdminForm(request.POST)

        if form.is_valid():

            AdminService.tambah(form)

            return redirect("/admin-data/")

    else:

        form = AdminForm()

    return render(request, "adminn/tambah.html", {
        "form": form
    })


def admin_detail(request, id):

    data = AdminService.detail(id)

    return render(request, "adminn/detail.html", {
        "data": data
    })


def admin_edit(request, id):

    data = AdminService.detail(id)

    if request.method == "POST":

        form = AdminForm(request.POST, instance=data)

        if form.is_valid():

            AdminService.edit(form)

            return redirect("/admin-data/")

    else:

        form = AdminForm(instance=data)

    return render(request, "adminn/edit.html", {
        "form": form
    })


def admin_hapus(request, id):

    data = AdminService.detail(id)

    if request.method == "POST":

        AdminService.hapus(id)

        return redirect("/admin-data/")

    return render(request, "adminn/hapus.html", {
        "data": data
    })

# ==========================
# DOKUMEN PERSYARATAN
# ==========================

def dokumen(request):

    data = DokumenPersyaratanService.semua()

    return render(request, "dokumen_persyaratan/index.html", {
        "data": data
    })


def dokumen_buat(request):

    if request.method == "POST":

        form = DokumenPersyaratanForm(request.POST)

        if form.is_valid():

            DokumenPersyaratanService.tambah(form)

            return redirect("/dokumen_persyaratan/")

    else:

        form = DokumenPersyaratanForm()

    return render(request, "dokumen_persyaratan/tambah.html", {
        "form": form
    })


def dokumen_detail(request, id):

    data = DokumenPersyaratanService.detail(id)

    return render(request, "dokumen_persyaratan/detail.html", {
        "data": data
    })


def dokumen_edit(request, id):

    data = DokumenPersyaratanService.detail(id)

    if request.method == "POST":

        form = DokumenPersyaratanForm(request.POST, instance=data)

        if form.is_valid():

            DokumenPersyaratanService.edit(form)

            return redirect("/dokumen_persyaratan/")

    else:

        form = DokumenPersyaratanForm(instance=data)

    return render(request, "dokumen_persyaratan/edit.html", {
        "form": form
    })


def dokumen_hapus(request, id):

    data = DokumenPersyaratanService.detail(id)

    if request.method == "POST":

        DokumenPersyaratanService.hapus(id)

        return redirect("/dokumen_persyaratan/")

    return render(request, "dokumen_persyaratan/hapus.html", {
        "data": data
    })


# ==========================
# FORMULIR PENDAFTARAN
# ==========================

def formulir_pendaftaran(request):

    data = FormulirPendaftaranService.semua()

    return render(request, "formulir_pendaftaran/index.html", {
        "data": data
    })


def formulir_pendaftaran_buat(request):

    if request.method == "POST":

        form = FormulirPendaftaranForm(request.POST)

        if form.is_valid():

            FormulirPendaftaranService.tambah(form)

            return redirect("/formulir/")

    else:

        form = FormulirPendaftaranForm()

    return render(request, "formulir_pendaftaran/tambah.html", {
        "form": form
    })


def formulir_pendaftaran_detail(request, id):

    data = FormulirPendaftaranService.detail(id)

    return render(request, "formulir_pendaftaran/detail.html", {
        "data": data
    })


def formulir_pendaftaran_edit(request, id):

    data = FormulirPendaftaranService.detail(id)

    if request.method == "POST":

        form = FormulirPendaftaranForm(request.POST, instance=data)

        if form.is_valid():

            FormulirPendaftaranService.edit(form)

            return redirect("/formulir/")

    else:

        form = FormulirPendaftaranForm(instance=data)

    return render(request, "formulir_pendaftaran/edit.html", {
        "form": form
    })


def formulir_pendaftaran_hapus(request, id):

    data = FormulirPendaftaranService.detail(id)

    if request.method == "POST":

        FormulirPendaftaranService.hapus(id)

        return redirect("/formulir/")

    return render(request, "formulir_pendaftaran/hapus.html", {
        "data": data
    })


# ==========================
# PENDAFTARAN
# ==========================



def pendaftaran(request):
    data = PendaftaranService.semua()

    return render(request, "pendaftaran/index.html", {
        "data": data
    })


def pendaftaran_buat(request):

    if request.method == "POST":
        form = PendaftaranForm(request.POST)

        if form.is_valid():
            PendaftaranService.tambah(form)
            return redirect("/pendaftaran/")
    else:
        form = PendaftaranForm()

    return render(request, "pendaftaran/tambah.html", {
        "form": form
    })


def pendaftaran_detail(request, id):

    data = PendaftaranService.detail(id)

    return render(request, "pendaftaran/detail.html", {
        "data": data
    })


def pendaftaran_edit(request, id):

    data = PendaftaranService.detail(id)

    if request.method == "POST":
        form = PendaftaranForm(request.POST, instance=data)

        if form.is_valid():
            PendaftaranService.edit(form)
            return redirect("/pendaftaran/")
    else:
        form = PendaftaranForm(instance=data)

    return render(request, "pendaftaran/edit.html", {
        "form": form
    })


def pendaftaran_hapus(request, id):

    if request.method == "POST":
        PendaftaranService.hapus(id)
        return redirect("/pendaftaran/")

    data = PendaftaranService.detail(id)

    return render(request, "pendaftaran/hapus.html", {
        "data": data
    })


# ==========================
# PENGUMUMAN
# ==========================

def pengumuman(request):

    data = PengumumanService.semua()

    return render(request, "pengumuman/index.html", {
        "data": data
    })


def pengumuman_buat(request):

    if request.method == "POST":

        form = PengumumanForm(request.POST)

        if form.is_valid():

            PengumumanService.tambah(form)

            return redirect("/pengumuman/")

    else:

        form = PengumumanForm()

    return render(request, "pengumuman/tambah.html", {
        "form": form
    })


def pengumuman_detail(request, id):

    data = PengumumanService.detail(id)

    return render(request, "pengumuman/detail.html", {
        "data": data
    })


def pengumuman_edit(request, id):

    data = PengumumanService.detail(id)

    if request.method == "POST":

        form = PengumumanForm(request.POST, instance=data)

        if form.is_valid():

            PengumumanService.edit(form)

            return redirect("/pengumuman/")

    else:

        form = PengumumanForm(instance=data)

    return render(request, "pengumuman/edit.html", {
        "form": form
    })


def pengumuman_hapus(request, id):

    data = PengumumanService.detail(id)

    if request.method == "POST":

        PengumumanService.hapus(id)

        return redirect("/pengumuman/")

    return render(request, "pengumuman/hapus.html", {
        "data": data
    })


# ==========================
# SELEKSI
# ==========================

def seleksi(request):

    data = SeleksiService.semua()

    return render(request, "seleksi/index.html", {
        "data": data
    })


def seleksi_buat(request):

    if request.method == "POST":

        form = SeleksiForm(request.POST)

        if form.is_valid():

            SeleksiService.tambah(form)

            return redirect("/seleksi/")

    else:

        form = SeleksiForm()

    return render(request, "seleksi/tambah.html", {
        "form": form
    })


def seleksi_detail(request, id):

    data = SeleksiService.detail(id)

    return render(request, "seleksi/detail.html", {
        "data": data
    })


def seleksi_edit(request, id):

    data = SeleksiService.detail(id)

    if request.method == "POST":

        form = SeleksiForm(request.POST, instance=data)

        if form.is_valid():

            SeleksiService.edit(form)

            return redirect("/seleksi/")

    else:

        form = SeleksiForm(instance=data)

    return render(request, "seleksi/edit.html", {
        "form": form
    })


def seleksi_hapus(request, id):

    data = SeleksiService.detail(id)

    if request.method == "POST":

        SeleksiService.hapus(id)

        return redirect("/seleksi/")

    return render(request, "seleksi/hapus.html", {
        "data": data
    })


# ==========================
# STATUS PENDAFTARAN
# ==========================

def status_pendaftaran(request):

    data = StatusPendaftaranService.semua()

    return render(request, "status_pendaftaran/index.html", {
        "data": data
    })


def status_pendaftaran_buat(request):

    if request.method == "POST":

        form = StatusPendaftaranForm(request.POST)

        if form.is_valid():

            StatusPendaftaranService.tambah(form)

            return redirect("/status/")

    else:

        form = StatusPendaftaranForm()

    return render(request, "status_pendaftaran/tambah.html", {
        "form": form
    })


def status_pendaftaran_detail(request, id):

    data = StatusPendaftaranService.detail(id)

    return render(request, "status_pendaftaran/detail.html", {
        "data": data
    })


def status_pendaftaran_edit(request, id):

    data = StatusPendaftaranService.detail(id)

    if request.method == "POST":

        form = StatusPendaftaranForm(request.POST, instance=data)

        if form.is_valid():

            StatusPendaftaranService.edit(form)

            return redirect("/status/")

    else:

        form = StatusPendaftaranForm(instance=data)

    return render(request, "status_pendaftaran/edit.html", {
        "form": form
    })


def status_pendaftaran_hapus(request, id):

    data = StatusPendaftaranService.detail(id)

    if request.method == "POST":

        StatusPendaftaranService.hapus(id)

        return redirect("/status/")

    return render(request, "status_pendaftaran/hapus.html", {
        "data": data
    })


# ==========================
# LAPORAN
# ==========================

def laporan(request):
    data = LaporanService.semua()
    return render(request, "laporan/index.html", {
        "data": data
    })


def laporan_buat(request):
    if request.method == "POST":
        form = LaporanForm(request.POST)

        if form.is_valid():
            LaporanService.tambah(form)
            return redirect("/laporan/")
    else:
        form = LaporanForm()

    return render(request, "laporan/tambah.html", {
        "form": form
    })


def laporan_detail(request, id):
    data = LaporanService.detail(id)

    return render(request, "laporan/detail.html", {
        "data": data
    })


def laporan_edit(request, id):
    data = LaporanService.detail(id)

    if request.method == "POST":
        form = LaporanForm(request.POST, instance=data)

        if form.is_valid():
            LaporanService.edit(form)
            return redirect("/laporan/")
    else:
        form = LaporanForm(instance=data)

    return render(request, "laporan/edit.html", {
        "form": form
    })


def laporan_hapus(request, id):
    LaporanService.hapus(id)
    return redirect("/laporan/")


# ==========================
# VERIFIKASI BERKAS
# ==========================

def verifikasi_berkas(request):

    data = VerifikasiBerkasService.semua()

    return render(request, "verifikasi_berkas/index.html", {
        "data": data
    })


def verifikasi_berkas_buat(request):

    if request.method == "POST":

        form = VerifikasiBerkasForm(request.POST)

        if form.is_valid():

            VerifikasiBerkasService.tambah(form)

            return redirect("/verifikasi/")

    else:

        form = VerifikasiBerkasForm()

    return render(request, "verifikasi_berkas/tambah.html", {
        "form": form
    })


def verifikasi_berkas_detail(request, id):

    data = VerifikasiBerkasService.detail(id)

    return render(request, "verifikasi_berkas/detail.html", {
        "data": data
    })


def verifikasi_berkas_edit(request, id):

    data = VerifikasiBerkasService.detail(id)

    if request.method == "POST":

        form = VerifikasiBerkasForm(request.POST, instance=data)

        if form.is_valid():

            VerifikasiBerkasService.edit(form)

            return redirect("/verifikasi/")

    else:

        form = VerifikasiBerkasForm(instance=data)

    return render(request, "verifikasi_berkas/edit.html", {
        "form": form
    })


def verifikasi_berkas_hapus(request, id):

    data = VerifikasiBerkasService.detail(id)

    if request.method == "POST":

        VerifikasiBerkasService.hapus(id)

        return redirect("/verifikasi/")

    return render(request, "verifikasi_berkas/hapus.html", {
        "data": data
    })


# ==========================
# NOTIFIKASI
# ==========================

def notifikasi(request):

    data = NotifikasiService.semua()

    return render(request, "notifikasi/index.html", {
        "data": data
    })


def notifikasi_buat(request):

    if request.method == "POST":

        form = NotifikasiForm(request.POST)

        if form.is_valid():

            NotifikasiService.tambah(form)

            return redirect("/notifikasi/")

    else:

        form = NotifikasiForm()

    return render(request, "notifikasi/tambah.html", {
        "form": form
    })


def notifikasi_detail(request, id):

    data = NotifikasiService.detail(id)

    return render(request, "notifikasi/detail.html", {
        "data": data
    })


def notifikasi_edit(request, id):

    data = NotifikasiService.detail(id)

    if request.method == "POST":

        form = NotifikasiForm(request.POST, instance=data)

        if form.is_valid():

            NotifikasiService.edit(form)

            return redirect("/notifikasi/")

    else:

        form = NotifikasiForm(instance=data)

    return render(request, "notifikasi/edit.html", {
        "form": form
    })


def notifikasi_hapus(request, id):

    data = NotifikasiService.detail(id)

    if request.method == "POST":

        NotifikasiService.hapus(id)

        return redirect("/notifikasi/")

    return render(request, "notifikasi/hapus.html", {
        "data": data
    })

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
verifikasi = verifikasi_berkas
verifikasi_buat = verifikasi_berkas_buat
verifikasi_detail = verifikasi_berkas_detail
verifikasi_edit = verifikasi_berkas_edit
verifikasi_hapus = verifikasi_berkas_hapus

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
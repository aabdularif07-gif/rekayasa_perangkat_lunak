from .models import (
    Users,
    CalonMahasiswa,
    Pendaftaran,
    FormulirPendaftaran,
    DokumenPersyaratan,
    Panitia,
    VerifikasiBerkas,
    Seleksi,
    Pengumuman,
    StatusPendaftaran,
    Notifikasi,
    Admin,
    Laporan,
)

# =====================================
# USERS
# =====================================

class UserService:

    @staticmethod
    def tambah(form):
        return form.save()

    @staticmethod
    def semua():
        return Users.objects.all()

    @staticmethod
    def detail(id):
        return Users.objects.get(id=id)

    @staticmethod
    def edit(form):
        return form.save()

    @staticmethod
    def hapus(id):
        Users.objects.get(id=id).delete()


# =====================================
# CALON MAHASISWA
# =====================================

class CalonMahasiswaService:

    @staticmethod
    def tambah(form):
        return form.save()

    @staticmethod
    def semua():
        return CalonMahasiswa.objects.all()

    @staticmethod
    def detail(id):
        return CalonMahasiswa.objects.get(id=id)

    @staticmethod
    def edit(form):
        return form.save()

    @staticmethod
    def hapus(id):
        CalonMahasiswa.objects.get(id=id).delete()


# =====================================
# PENDAFTARAN
# =====================================

class PendaftaranService:

    @staticmethod
    def tambah(form):
        return form.save()

    @staticmethod
    def semua():
        return Pendaftaran.objects.all()

    @staticmethod
    def detail(id):
        return Pendaftaran.objects.get(id=id)

    @staticmethod
    def edit(form):
        return form.save()

    @staticmethod
    def hapus(id):
        Pendaftaran.objects.get(id=id).delete()


# =====================================
# FORMULIR PENDAFTARAN
# =====================================

class FormulirPendaftaranService:

    @staticmethod
    def tambah(form):
        return form.save()

    @staticmethod
    def semua():
        return FormulirPendaftaran.objects.all()

    @staticmethod
    def detail(id):
        return FormulirPendaftaran.objects.get(id=id)

    @staticmethod
    def edit(form):
        return form.save()

    @staticmethod
    def hapus(id):
        FormulirPendaftaran.objects.get(id=id).delete()


# =====================================
# DOKUMEN PERSYARATAN
# =====================================

class DokumenPersyaratanService:

    @staticmethod
    def tambah(form):
        return form.save()

    @staticmethod
    def semua():
        return DokumenPersyaratan.objects.all()

    @staticmethod
    def detail(id):
        return DokumenPersyaratan.objects.get(id=id)

    @staticmethod
    def edit(form):
        return form.save()

    @staticmethod
    def hapus(id):
        DokumenPersyaratan.objects.get(id=id).delete()


# =====================================
# PANITIA
# =====================================

class PanitiaService:

    @staticmethod
    def tambah(form):
        return form.save()

    @staticmethod
    def semua():
        return Panitia.objects.all()

    @staticmethod
    def detail(id):
        return Panitia.objects.get(id=id)

    @staticmethod
    def edit(form):
        return form.save()

    @staticmethod
    def hapus(id):
        Panitia.objects.get(id=id).delete()


# =====================================
# VERIFIKASI BERKAS
# =====================================

class VerifikasiBerkasService:

    @staticmethod
    def tambah(form):
        return form.save()

    @staticmethod
    def semua():
        return VerifikasiBerkas.objects.all()

    @staticmethod
    def detail(id):
        return VerifikasiBerkas.objects.get(id=id)

    @staticmethod
    def edit(form):
        return form.save()

    @staticmethod
    def hapus(id):
        VerifikasiBerkas.objects.get(id=id).delete()


# =====================================
# SELEKSI
# =====================================

class SeleksiService:

    @staticmethod
    def tambah(form):
        return form.save()

    @staticmethod
    def semua():
        return Seleksi.objects.all()

    @staticmethod
    def detail(id):
        return Seleksi.objects.get(id=id)

    @staticmethod
    def edit(form):
        return form.save()

    @staticmethod
    def hapus(id):
        Seleksi.objects.get(id=id).delete()


# =====================================
# PENGUMUMAN
# =====================================

class PengumumanService:

    @staticmethod
    def tambah(form):
        return form.save()

    @staticmethod
    def semua():
        return Pengumuman.objects.all()

    @staticmethod
    def detail(id):
        return Pengumuman.objects.get(id=id)

    @staticmethod
    def edit(form):
        return form.save()

    @staticmethod
    def hapus(id):
        Pengumuman.objects.get(id=id).delete()


# =====================================
# STATUS PENDAFTARAN
# =====================================

class StatusPendaftaranService:

    @staticmethod
    def tambah(form):
        return form.save()

    @staticmethod
    def semua():
        return StatusPendaftaran.objects.all()

    @staticmethod
    def detail(id):
        return StatusPendaftaran.objects.get(id=id)

    @staticmethod
    def edit(form):
        return form.save()

    @staticmethod
    def hapus(id):
        StatusPendaftaran.objects.get(id=id).delete()


# =====================================
# NOTIFIKASI
# =====================================

class NotifikasiService:

    @staticmethod
    def tambah(form):
        return form.save()

    @staticmethod
    def semua():
        return Notifikasi.objects.all()

    @staticmethod
    def detail(id):
        return Notifikasi.objects.get(id=id)

    @staticmethod
    def edit(form):
        return form.save()

    @staticmethod
    def hapus(id):
        Notifikasi.objects.get(id=id).delete()


# =====================================
# ADMIN
# =====================================

class AdminService:

    @staticmethod
    def tambah(form):
        return form.save()

    @staticmethod
    def semua():
        return Admin.objects.all()

    @staticmethod
    def detail(id):
        return Admin.objects.get(id=id)

    @staticmethod
    def edit(form):
        return form.save()

    @staticmethod
    def hapus(id):
        Admin.objects.get(id=id).delete()


# =====================================
# LAPORAN
# =====================================

class LaporanService:

    @staticmethod
    def tambah(form):
        return form.save()

    @staticmethod
    def semua():
        return Laporan.objects.all()

    @staticmethod
    def detail(id):
        return Laporan.objects.get(id=id)

    @staticmethod
    def edit(form):
        return form.save()

    @staticmethod
    def hapus(id):
        Laporan.objects.get(id=id).delete()
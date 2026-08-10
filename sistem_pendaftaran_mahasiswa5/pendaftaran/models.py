from django.db import models


# ==========================
# USERS
# ==========================

class Users(models.Model):
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=255)
    nama_lengkap = models.CharField(max_length=100)
    email = models.EmailField(max_length=100, unique=True)
    no_hp = models.CharField(max_length=20)
    role = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nama_lengkap


# ==========================
# CALON MAHASISWA
# ==========================

class CalonMahasiswa(models.Model):
    id_user = models.ForeignKey(
        Users,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    nik = models.CharField(max_length=20)
    tempat_lahir = models.CharField(max_length=100)
    tanggal_lahir = models.DateField()
    jenis_kelamin = models.CharField(max_length=1)
    alamat = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.id_user:
            return f"Calon: {self.id_user.nama_lengkap}"
        return f"Calon: {self.nik}"


# ==========================
# PENDAFTARAN
# ==========================

class Pendaftaran(models.Model):
    id_calon = models.ForeignKey(CalonMahasiswa, on_delete=models.CASCADE)
    tanggal_daftar = models.DateField()
    jalur_pendaftaran = models.CharField(max_length=50)
    prodi_pilihan = models.CharField(max_length=100)
    status = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.id_calon.id_user:
            return f"Pendaftaran - {self.id_calon.id_user.nama_lengkap}"
        return f"Pendaftaran - {self.id_calon.nik}"


# ==========================
# FORMULIR PENDAFTARAN
# ==========================

class FormulirPendaftaran(models.Model):
    id_pendaftaran = models.ForeignKey(Pendaftaran, on_delete=models.CASCADE)
    nama_ayah = models.CharField(max_length=100)
    nama_ibu = models.CharField(max_length=100)
    alamat_asal = models.TextField()
    sekolah_asal = models.CharField(max_length=100)
    tahun_lulus = models.DateField()
    no_ijazah = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.id_pendaftaran.id_calon.id_user:
            return f"Formulir {self.id_pendaftaran.id_calon.id_user.nama_lengkap}"
        return f"Formulir {self.id_pendaftaran.id_calon.nik}"


# ==========================
# DOKUMEN
# ==========================

class DokumenPersyaratan(models.Model):
    id_pendaftaran = models.ForeignKey(Pendaftaran, on_delete=models.CASCADE)
    jenis_dokumen = models.CharField(max_length=100)
    file_path = models.CharField(max_length=255)
    keterangan = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.id_pendaftaran.id_calon.id_user:
            return f"{self.jenis_dokumen} - {self.id_pendaftaran.id_calon.id_user.nama_lengkap}"
        return f"{self.jenis_dokumen} - {self.id_pendaftaran.id_calon.nik}"


# ==========================
# PANITIA
# ==========================

class Panitia(models.Model):
    id_user = models.ForeignKey(Users, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Panitia: {self.id_user.nama_lengkap}"


# ==========================
# VERIFIKASI BERKAS
# ==========================

class VerifikasiBerkas(models.Model):
    id_dokumen = models.ForeignKey(DokumenPersyaratan, on_delete=models.CASCADE)
    id_panitia = models.ForeignKey(Panitia, on_delete=models.CASCADE)
    status = models.CharField(max_length=50)
    catatan = models.TextField()
    tanggal_verifikasi = models.DateField()

    def __str__(self):
        return f"Verifikasi Dokumen {self.id_dokumen.id}"


# ==========================
# SELEKSI
# ==========================

class Seleksi(models.Model):
    id_pendaftaran = models.ForeignKey(Pendaftaran, on_delete=models.CASCADE)
    tahap = models.CharField(max_length=100)
    nilai = models.DecimalField(max_digits=5, decimal_places=2)
    hasil = models.CharField(max_length=50)
    tanggal_seleksi = models.DateField()
    catatan = models.TextField()

    def __str__(self):
        if self.id_pendaftaran.id_calon.id_user:
            return f"Seleksi {self.id_pendaftaran.id_calon.id_user.nama_lengkap} - {self.hasil}"
        return f"Seleksi {self.id_pendaftaran.id_calon.nik} - {self.hasil}"


# ==========================
# PENGUMUMAN
# ==========================

class Pengumuman(models.Model):
    id_seleksi = models.ForeignKey(Seleksi, on_delete=models.CASCADE)
    judul = models.CharField(max_length=150)
    isi = models.TextField()
    tanggal_publish = models.DateField()

    def __str__(self):
        return self.judul


# ==========================
# STATUS
# ==========================

class StatusPendaftaran(models.Model):
    id_pendaftaran = models.ForeignKey(Pendaftaran, on_delete=models.CASCADE)
    status = models.CharField(max_length=50)
    keterangan = models.TextField()
    tanggal_status = models.DateField()

    def __str__(self):
        return f"Status: {self.status}"


# ==========================
# NOTIFIKASI
# ==========================

class Notifikasi(models.Model):
    id_pendaftaran = models.ForeignKey(Pendaftaran, on_delete=models.CASCADE)
    judul = models.CharField(max_length=150)
    pesan = models.TextField()
    tanggal_kirim = models.DateField()
    status_baca = models.CharField(max_length=50)

    def __str__(self):
        return self.judul


# ==========================
# ADMIN
# ==========================

class Admin(models.Model):
    id_user = models.ForeignKey(Users, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Admin: {self.id_user.nama_lengkap}"


# ==========================
# LAPORAN
# ==========================

class Laporan(models.Model):
    id_admin = models.ForeignKey(Admin, on_delete=models.CASCADE)
    jenis_laporan = models.CharField(max_length=100)
    periode_mulai = models.DateField()
    periode_selesai = models.DateField()
    file_laporan = models.CharField(max_length=255)
    tanggal_generate = models.DateField()

    def __str__(self):
        return f"Laporan {self.jenis_laporan}"
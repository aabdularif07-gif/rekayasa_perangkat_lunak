from django import forms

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


from django import forms
from django.core.exceptions import ValidationError
from .models import Users


class UsersForm(forms.ModelForm):

    class Meta:
        model = Users
        fields = "__all__"

    def clean_username(self):
        username = self.cleaned_data["username"]

        if not username.replace(" ", "").isalpha():
            raise ValidationError("Username hanya boleh berisi huruf.")

        return username

    def clean_nama_lengkap(self):
        nama_lengkap = self.cleaned_data["nama_lengkap"]

        if not nama_lengkap.replace(" ", "").isalpha():
            raise ValidationError("Nama lengkap hanya boleh berisi huruf.")

        return nama_lengkap


class CalonMahasiswaForm(forms.ModelForm):
    class Meta:
        model = CalonMahasiswa
        fields = "__all__"

        widgets = {
            "tanggal_lahir": forms.DateInput(attrs={"type": "date"}),

            "jenis_kelamin": forms.Select(choices=[
                ("", "---------"),
                ("Laki-laki", "Laki-laki"),
                ("Perempuan", "Perempuan"),
            ]),
        }

    def clean_tempat_lahir(self):
            tempat_lahir = self.cleaned_data["tempat_lahir"]
    
            if not tempat_lahir.replace(" ", "").isalpha():
                raise ValidationError("Nama lengkap hanya boleh berisi huruf.")
    
            return tempat_lahir

    def clean_nik(self):
        nik = self.cleaned_data["nik"]

        if not nik.isdigit():
            raise ValidationError("NIK hanya boleh berisi angka.")

        return nik
    


class PendaftaranForm(forms.ModelForm):
    class Meta:
        model = Pendaftaran
        fields = "__all__"

        widgets = {
                "tanggal_daftar": forms.DateInput(attrs={"type": "date"}),
        }    

    def clean_jalur_pendaftaran(self):
        jalur = self.cleaned_data["jalur_pendaftaran"]

        if not jalur.replace(" ", "").isalpha():
            raise ValidationError("Jalur pendaftaran hanya boleh berisi huruf.")

        return jalur

    def clean_prodi_pilihan(self):
        prodi = self.cleaned_data["prodi_pilihan"]

        if not prodi.replace(" ", "").isalpha():
            raise ValidationError("Program studi hanya boleh berisi huruf.")

        return prodi

    def clean_status(self):
        status = self.cleaned_data["status"]

        if not status.replace(" ", "").isalpha():
            raise ValidationError("Status hanya boleh berisi huruf.")

        return status


class FormulirPendaftaranForm(forms.ModelForm):
    class Meta:
        model = FormulirPendaftaran
        fields = "__all__"

        widgets = {
            "tahun_lulus": forms.DateInput(attrs={"type": "date"}),
        }

    def clean_nama_ayah(self):
        nama_ayah = self.cleaned_data["nama_ayah"]

        if not nama_ayah.replace(" ", "").isalpha():
            raise ValidationError("Nama ayah hanya boleh berisi huruf.")

        return nama_ayah

    def clean_nama_ibu(self):
        nama_ibu = self.cleaned_data["nama_ibu"]

        if not nama_ibu.replace(" ", "").isalpha():
            raise ValidationError("Nama ibu hanya boleh berisi huruf.")

        return nama_ibu

    def clean_sekolah_asal(self):
        sekolah = self.cleaned_data["sekolah_asal"]

        if not sekolah.replace(" ", "").isalpha():
            raise ValidationError("Sekolah asal hanya boleh berisi huruf.")

        return sekolah

    def clean_no_ijazah(self):
        no_ijazah = self.cleaned_data["no_ijazah"]

        if not no_ijazah.isdigit():
            raise ValidationError("Nomor ijazah hanya boleh berisi angka.")

        return no_ijazah


class DokumenPersyaratanForm(forms.ModelForm):
    class Meta:
        model = DokumenPersyaratan
        fields = "__all__"


class PanitiaForm(forms.ModelForm):
    class Meta:
        model = Panitia
        fields = "__all__"


class VerifikasiBerkasForm(forms.ModelForm):
    class Meta:
        model = VerifikasiBerkas
        fields = "__all__"

        widgets = {
            "tanggal_verifikasi": forms.DateInput(attrs={"type": "date"}),
        }

class SeleksiForm(forms.ModelForm):
    class Meta:
        model = Seleksi
        fields = "__all__"

        widgets = {
            "tanggal_seleksi": forms.DateInput(attrs={"type": "date"}),
        }

    def clean_hasil(self):
        hasil = self.cleaned_data["hasil"]

        if not hasil.replace(" ", "").isalpha():
            raise ValidationError("Hasil hanya boleh berisi huruf.")

        return hasil


class PengumumanForm(forms.ModelForm):
    class Meta:
        model = Pengumuman
        fields = "__all__"

        widgets = {
            "tanggal_publish": forms.DateInput(attrs={"type": "date"}),
        }


class StatusPendaftaranForm(forms.ModelForm):
    class Meta:
        model = StatusPendaftaran
        fields = "__all__"

        widgets = {
                "tanggal_status": forms.DateInput(attrs={"type": "date"}),
        }


class NotifikasiForm(forms.ModelForm):
    class Meta:
        model = Notifikasi
        fields = "__all__"

        widgets = {
                "tanggal_kirim": forms.DateInput(attrs={"type": "date"}),
        }


class AdminForm(forms.ModelForm):
    class Meta:
        model = Admin
        fields = "__all__"


class LaporanForm(forms.ModelForm):
    class Meta:
        model = Laporan
        fields = "__all__"

        widgets = {
                "periode_mulai": forms.DateInput(attrs={"type": "date"}),
                "periode_selesai": forms.DateInput(attrs={"type": "date"}),
                "tanggal_generate": forms.DateInput(attrs={"type": "date"}),
        }
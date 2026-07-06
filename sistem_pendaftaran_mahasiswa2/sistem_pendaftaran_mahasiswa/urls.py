"""
URL configuration for sistem_pendaftaran_mahasiswa project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from pendaftaran import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # HOME
    path('', views.home),

    # USERS
    path('users/', views.users),
    path('users/buat/', views.users_buat),
    path('users/<int:id>/', views.users_detail),
    path('users/<int:id>/edit/', views.users_edit),
    path('users/<int:id>/hapus/', views.users_hapus),

    # CALON MAHASISWA
    path('calon-mahasiswa/', views.calon_mahasiswa),
    path('calon-mahasiswa/buat/', views.calon_mahasiswa_buat),
    path('calon-mahasiswa/<int:id>/', views.calon_mahasiswa_detail),
    path('calon-mahasiswa/<int:id>/edit/', views.calon_mahasiswa_edit),
    path('calon-mahasiswa/<int:id>/hapus/', views.calon_mahasiswa_hapus),

    # PENDAFTARAN
    path('pendaftaran/', views.pendaftaran),
    path('pendaftaran/buat/', views.pendaftaran_buat),
    path('pendaftaran/<int:id>/', views.pendaftaran_detail),
    path('pendaftaran/<int:id>/edit/', views.pendaftaran_edit),
    path('pendaftaran/<int:id>/hapus/', views.pendaftaran_hapus),

    # FORMULIR
    path('formulir/', views.formulir),
    path('formulir/buat/', views.formulir_buat),
    path('formulir/<int:id>/', views.formulir_detail),
    path('formulir/<int:id>/edit/', views.formulir_edit),
    path('formulir/<int:id>/hapus/', views.formulir_hapus),

    # DOKUMEN
    path('dokumen/', views.dokumen),
    path('dokumen/upload/', views.dokumen_buat),
    path('dokumen/<int:id>/', views.dokumen_detail),
    path('dokumen/<int:id>/edit/', views.dokumen_edit),
    path('dokumen/<int:id>/hapus/', views.dokumen_hapus),

    # VERIFIKASI
    path('verifikasi/', views.verifikasi),
    path('verifikasi/buat/', views.verifikasi_buat),
    path('verifikasi/<int:id>/', views.verifikasi_detail),
    path('verifikasi/<int:id>/edit/', views.verifikasi_edit),
    path('verifikasi/<int:id>/hapus/', views.verifikasi_hapus),

    # SELEKSI
    path('seleksi/', views.seleksi),
    path('seleksi/buat/', views.seleksi_buat),
    path('seleksi/<int:id>/', views.seleksi_detail),
    path('seleksi/<int:id>/edit/', views.seleksi_edit),
    path('seleksi/<int:id>/hapus/', views.seleksi_hapus),

    # PENGUMUMAN
    path('pengumuman/', views.pengumuman),
    path('pengumuman/buat/', views.pengumuman_buat),
    path('pengumuman/<int:id>/', views.pengumuman_detail),
    path('pengumuman/<int:id>/edit/', views.pengumuman_edit),
    path('pengumuman/<int:id>/hapus/', views.pengumuman_hapus),

    # STATUS
    path('status/', views.status),
    path('status/buat/', views.status_buat),
    path('status/<int:id>/', views.status_detail),
    path('status/<int:id>/edit/', views.status_edit),
    path('status/<int:id>/hapus/', views.status_hapus),

    # NOTIFIKASI
    path('notifikasi/', views.notifikasi),
    path('notifikasi/buat/', views.notifikasi_buat),
    path('notifikasi/<int:id>/', views.notifikasi_detail),
    path('notifikasi/<int:id>/edit/', views.notifikasi_edit),
    path('notifikasi/<int:id>/hapus/', views.notifikasi_hapus),

    # PANITIA
    path('panitia/', views.panitia),
    path('panitia/buat/', views.panitia_buat),
    path('panitia/<int:id>/', views.panitia_detail),
    path('panitia/<int:id>/edit/', views.panitia_edit),
    path('panitia/<int:id>/hapus/', views.panitia_hapus),

    # ADMIN USER
    path('admin-user/', views.admin_user),
    path('admin-user/buat/', views.admin_user_buat),
    path('admin-user/<int:id>/', views.admin_user_detail),
    path('admin-user/<int:id>/edit/', views.admin_user_edit),
    path('admin-user/<int:id>/hapus/', views.admin_user_hapus),

    # LAPORAN
    path('laporan/', views.laporan),
    path('laporan/buat/', views.laporan_buat),
    path('laporan/<int:id>/', views.laporan_detail),
    path('laporan/<int:id>/edit/', views.laporan_edit),
    path('laporan/<int:id>/hapus/', views.laporan_hapus),
]
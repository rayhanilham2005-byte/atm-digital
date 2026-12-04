
from abc import ABC, abstractmethod
from datetime import datetime


# =====================================
# ABSTRACT CLASS
# =====================================

class OperasiATM(ABC):

    @abstractmethod
    def proses(self, rekening):
        pass


# =====================================
# CLASS REKENING
# =====================================

class Rekening:

    def __init__(self, nama, nomor, pin, saldo):
        self.nama = nama
        self.nomor = nomor
        self.__pin = str(pin)
        self.__saldo = saldo
        self.riwayat = []

    # ENCAPSULATION
    def verifikasi_pin(self, pin):
        return self.__pin == str(pin)

    def cek_saldo(self):
        return self.__saldo

    def tambah_saldo(self, jumlah):
        if jumlah <= 0:
            return False

        self.__saldo += jumlah
        return True

    def kurangi_saldo(self, jumlah):
        if jumlah <= 0 or jumlah > self.__saldo:
            return False

        self.__saldo -= jumlah
        return True

    def catat_transaksi(self, jenis, jumlah, keterangan):
        self.riwayat.append({
            "Tanggal": datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            ),
            "Jenis Transaksi": jenis,
            "Jumlah": jumlah,
            "Keterangan": keterangan
        })


# =====================================
# CLASS TARIK TUNAI
# =====================================

class TarikTunai(OperasiATM):

    def __init__(self, jumlah):
        self.jumlah = jumlah

    def proses(self, rekening):
        if self.jumlah <= 0:
            return False, "Jumlah penarikan tidak valid."

        if not rekening.kurangi_saldo(self.jumlah):
            return False, "Saldo tidak mencukupi."

        rekening.catat_transaksi(
            "Tarik Tunai",
            self.jumlah,
            "Penarikan uang melalui ATM"
        )

        return True, "Penarikan tunai berhasil."


# =====================================
# CLASS SETOR TUNAI
# =====================================

class SetorTunai(OperasiATM):

    def __init__(self, jumlah):
        self.jumlah = jumlah

    def proses(self, rekening):
        if not rekening.tambah_saldo(self.jumlah):
            return False, "Jumlah setoran tidak valid."

        rekening.catat_transaksi(
            "Setor Tunai",
            self.jumlah,
            "Setoran uang melalui ATM"
        )

        return True, "Setoran tunai berhasil."


# =====================================
# CLASS TRANSFER
# =====================================

class Transfer(OperasiATM):

    def __init__(self, tujuan, jumlah):
        self.tujuan = tujuan
        self.jumlah = jumlah

    def proses(self, rekening):
        if self.jumlah <= 0:
            return False, "Jumlah transfer tidak valid."

        if rekening.nomor == self.tujuan.nomor:
            return False, "Tidak bisa transfer ke rekening sendiri."

        if not rekening.kurangi_saldo(self.jumlah):
            return False, "Saldo tidak mencukupi."

        self.tujuan.tambah_saldo(self.jumlah)

        rekening.catat_transaksi(
            "Transfer Keluar",
            self.jumlah,
            f"Ke rekening {self.tujuan.nomor}"
        )

        self.tujuan.catat_transaksi(
            "Transfer Masuk",
            self.jumlah,
            f"Dari rekening {rekening.nomor}"
        )

        return True, "Transfer berhasil."


# =====================================
# CLASS CEK SALDO
# =====================================

class CekSaldo(OperasiATM):

    def proses(self, rekening):
        return True, rekening.cek_saldo()


# =====================================
# OBJECT / DATA REKENING
# =====================================

def buat_daftar_rekening():

    rekening1 = Rekening(
        "Rayhan Ilham Khoiri",
        "1234567890",
        "123456",
        5000000
    )

    rekening2 = Rekening(
        "Andi Saputra",
        "0987654321",
        "654321",
        3000000
    )

    return {
        rekening1.nomor: rekening1,
        rekening2.nomor: rekening2
    }

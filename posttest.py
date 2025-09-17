# Class Main
class Main:
    def __init__(self):
        pass

    def main(self):
        pass

    def uiLogin(self):
        pass

    def uiMenu(self):
        pass

    def uiHitungPembayaran(self):
        pass

    def uiCetakStruk(self):
        pass


# Class LoginKasir
class LoginKasir:
    def __init__(self, username="", password=""):
        self.username = username
        self.password = password

    def validasiLogin(self):
        pass

    def logout(self):
        pass


# Class KoneksiDatabase
class KoneksiDatabase:
    def __init__(self, host="", database="", userName="", password=""):
        self.host = host
        self.database = database
        self.userName = userName
        self.password = password

    def membukaKoneksi(self):
        pass

    def eksekusiQuerySelect(self):
        pass

    def eksekusiQueryInsert(self):
        pass

    def eksekusiQueryUpdate(self):
        pass

    def eksekusiQueryDelete(self):
        pass

    def tutupKoneksi(self):
        pass


# Class HitungPembayaran
class HitungPembayaran:
    def __init__(self, idMenu="", namaMenu="", harga=0.0, jumlah=0, totalHarga=0.0):
        self.idMenu = idMenu
        self.namaMenu = namaMenu
        self.harga = harga
        self.jumlah = jumlah
        self.totalHarga = totalHarga

    def insertPembayaran(self):
        pass

    def updatePembayaran(self):
        pass

    def deleteDataPembayaran(self):
        pass

    def cariDataPembayaranByIdMenu(self):
        pass


# Class PembayaranTunai
class PembayaranTunai(HitungPembayaran):
    def hitungTotalHarga(self):
        pass

# Class PembayaranByCard
class PembayaranByCard(HitungPembayaran):
    def hitungTotalHarga(self):
        pass


# Class TabelHitungPembayaran
class TabelHitungPembayaran:
    def __init__(self, idMenu="", namaMenu="", harga=0.0, jumlah=0, totalHarga=0.0):
        self.idMenu = idMenu
        self.namaMenu = namaMenu
        self.harga = harga
        self.jumlah = jumlah
        self.totalHarga = totalHarga

    def setIdMenu(self, idMenu):
        pass
    def getIdMenu(self): 
        pass
    def setNamaMenu(self, namaMenu): 
        pass
    def getNamaMenu(self): 
        pass
    def setHarga(self, harga): 
        pass
    def getHarga(self): 
        pass
    def setJumlah(self, jumlah): 
        pass
    def getJumlah(self): 
        pass
    def setTotalHarga(self, totalHarga): 
        pass
    def getTotalHarga(self): 
        pass


# Class TabelPembayaranByCard
class TabelPembayaranByCard:
    def __init__(self, idCard="", jenisCard="", namaBank="", totalHarga=0.0):
        self.idCard = idCard
        self.jenisCard = jenisCard
        self.namaBank = namaBank
        self.totalHarga = totalHarga

    def setIdCard(self, idCard):
        pass
    def getIdCard(self): 
        pass
    def setJenisCard(self, jenisCard): 
        pass
    def getJenisCard(self): 
        pass
    def setNamaBank(self, namaBank): 
        pass
    def getNamaBank(self): 
        pass
    def setTotalHarga(self, totalHarga): 
        pass
    def getTotalHarga(self):
        pass


# Class CetakStruk
class CetakStruk:
    def __init__(self):
        pass

    def cetakStruk(self):
        pass


# Class TctakStruk
class TcetakStruk:
    def __init__(self, noStruk="", totalHarga=0.0):
        self.noStruk = noStruk
        self.totalHarga = totalHarga


if __name__ == "main":
    kasir1 = LoginKasir("admin", "1234456")
    db1 = KoneksiDatabase("localhost", "db_kasir", "root", "")
    pesanan1 = HitungPembayaran("M01", "Kwetiau", 20000, 2)
    tunai = PembayaranTunai()
    card = PembayaranByCard()
    struk = CetakStruk()
    tStruk = TcetakStruk("S001", 40000)
    tabel = TabelHitungPembayaran("M01", "Kwetiau", 20000, 2)
    tabelCard = TabelPembayaranByCard("C01", "Debit", "BCA", 40000)

    app = Main()
    app.main()
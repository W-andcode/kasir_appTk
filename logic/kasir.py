
class Kasir:
    def __init__(self,produk_repo):
        self.produk_repo = produk_repo
        self.keranjang = []
        self.total = 0

    def tambah_produk(self, id_barang, jumlah):
        produk = self.produk_repo.get_produk_by_id(id_barang)

        if produk is None:
            return "produk tidak di temukan"
               
        if produk.stok < jumlah:
            return "stok produk ini habis"
            
        subtotal = produk.harga * jumlah
        self.total += subtotal

        produk.stok -= jumlah # stok kurangi jumlah
        self.produk_repo.update_stok(produk.id, produk.stok) # hasil pengurangan di kirim ke repo lalu update stok

        self.keranjang.append({
            "produk": produk,
            "jumlah": jumlah,
            "subtotal": subtotal
        })

        return "ok"
            
        
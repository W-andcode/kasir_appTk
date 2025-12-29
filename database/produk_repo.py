from models.produk import Produk

class produkRepo:
    def __init__(self,database):
        self.database = database
    def get_all_produk(self):
         # 1. minta koneksi ke database
        conn = self.database.get_connection()
        cursor = conn.cursor() 
        
        query = ("SELECT * FROM produk")
        cursor.execute(query)

        rows = cursor.fetchall()
        daftar_produk =[]
        for row in rows:
            produk = Produk(
                id_barang = row[0],
                nama_barang = row[1],
                harga_barang = row[2],
                stok_barang = row[3]
            )
            daftar_produk.append(produk)

        #tutup koneksi
        cursor.close()
        conn.close()

        return daftar_produk

    def get_produk_by_id(self, id_barang):
        conn = self.database.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id_barang, nama_barang, harga_barang, stok_barang FROM produk WHERE id_barang=%s",(id_barang,))

        row = cursor.fetchone()
        conn.close()

        if row :
            return Produk(row[0], row[1], row[2], row[3])
        return None
    
    def update_stok(self, id_barang, stok_baru):
        conn = self.database.get_connection()
        cursor = conn.cursor()

        cursor.execute("UPDATE produk SET stok_barang = %s WHERE id_barang = %s", (stok_baru, id_barang))

        conn.commit()
        conn.close
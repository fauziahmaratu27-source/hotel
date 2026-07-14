print("SISTEM KASIR DAYANA HOTEL")
nama_tamu=input("Masukkan nama tamu:")
tipe_kamar=int(input("Masukkan tipe kamar(1 untuk Standar, 2 untuk Deluxe):"))
jumlah_malam=int(input("Masukkan jumlah malam tamu menginap:"))
pakai_sarapan=input("Apakah mau tambah sarapan? (y/t):").lower()
print("HARGA DAN DISKON")
if tipe_kamar==1:
	harga_kamar=300000
elif tipe_kamar==2:
	harga_kamar=600000
if pakai_sarapan=='y':
	biaya_sarapan=50000*jumlah_malam
else:
	biaya_sarapan=0
total_harga_kamar=harga_kamar*jumlah_malam
if jumlah_malam>5:
	diskon=total_harga_kamar*0.1
else:
	diskon=0
print("NOTA PEMBAYARAN DAYANA HOTEL")
print(f"Nama Tamu:{nama_tamu}")
print(f"Total Kamar:Rp{total_harga_kamar}")
print(f"Diskon:Rp{diskon}")
print(f"Tambahan:Rp{biaya_sarapan}")
print(f"Total Bayar:Rp{total_harga_kamar}")
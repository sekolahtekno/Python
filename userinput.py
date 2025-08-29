# # nama = input("masukkan nama anda: ")
# # print("panjang nama anda sebanyak: ", len(nama), "karakter")

# angka = input("masukkan angka: ")
# angka = int(angka) + 10
# print(angka)

nama_brg = 'keyboard'
harga_brg = 100000
tarif_ppn = 0.1
diberi_pajak = True

if diberi_pajak:
    print("\nNama Barang: ", nama_brg)
    print(f"Harga Barang: Rp{harga_brg: .2f}") #tipe data float, set
    pajak_penjualan = harga_brg * tarif_ppn
    print(f"Pajak Penjualan: Rp{pajak_penjualan: .2f}")
    total = harga_brg + pajak_penjualan
    print(f"Total : Rp{total:.2f}")

print("\n Terimakasih sudah berbelanja..")

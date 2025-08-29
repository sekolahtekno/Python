# matahari = "terbenam"

# if matahari == "terbit":
#     print("selamat pagi dunia")

# print("kamu keren..!")

nama_barang = input('masukkan nama barang: ')
harga_barang = float(input('masukkan harga barang:'))
tarif_ppn = 0.1
diberi_pajak = False

if diberi_pajak:
    print("\nNama Brang: ", nama_barang)
    print(f"Harga Barang: Rp{harga_barang: .2f}")
    pajak_penjualan = harga_barang * tarif_ppn
    print(f"Pajak Penjualan: Rp{pajak_penjualan: .2f}")
    total = harga_barang + pajak_penjualan
    print(f"Total:Rp{total: .2f} ")

print("\n Terimakasih sudah berbelanja... ")



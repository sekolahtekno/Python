total = 100000
tarif_ppn = 0.1
diberi_pajak = True

if diberi_pajak:
    print(f"Subtotal : Rp{total: .2f}")
    pajak_penjualan = total * tarif_ppn
    print(f"Pajak Penjualan: Rp{pajak_penjualan: .2f}")
    total = total + pajak_penjualan
print(f"Total : Rp{total:.2f}")

# total = 100000
# tarif_ppn = 0.1
# diberi_pajak = True

# if diberi_pajak:
#     print(f"Subtotal : Rp{total: .2f}")
#     pajak_penjualan = total * tarif_ppn
#     print(f"Pajak Penjualan: Rp{pajak_penjualan: .2f}")
#     total = total + pajak_penjualan
# print(f"Total : Rp{total:.2f}")

# matahari = "terbenam"

# if matahari == "terbit":
#     print('selamat pagi dunia')

# print('saya ngapain?')

# nama_brg = input('masukkan nama barang: ')
# harga_brg = float(input("masukkan harga barang: "))
# tarif_ppn = 0.1
# diberi_pajak = False

# if diberi_pajak:
#     print("\nNama Barang: ", nama_brg)
#     print(f"Harga Barang: Rp{harga_brg: .2f}")
#     pajak_penjualan = harga_brg * tarif_ppn
#     print(f"Pajak Penjualan: Rp{pajak_penjualan: .2f}")
#     total = harga_brg + pajak_penjualan
#     print(f"Total : Rp{total:.2f}")

# print("\n Terimakasih sudah berbelanja..")






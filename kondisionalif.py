import datetime as tgl
sekarang = tgl.datetime.now()

if sekarang.hour >= 5 and sekarang.hour < 12:
    print("selamat pagi")

elif sekarang.hour >= 12 and sekarang.hour < 17:
    print("selamat siang")

elif sekarang.hour >= 17 and sekarang.hour < 19:
    print("selamat sore")

else:
    print("selamat malam")

print("kalian hebat!")












import datetime as tgl
sekarang = tgl.datetime.now()

# if sekarang.hour < 12:
#     print("selamat pagi")
# else:
#     print("selamat sore")



if sekarang.hour >= 5 and sekarang.hour < 12: 
    print("\nSelamat pagi!")
elif sekarang.hour >= 12 and sekarang.hour < 17: 
    print("\nSelamat siang!")
elif sekarang.hour >= 17 and sekarang.hour < 19: 
    print("\nSelamat sore!")
else: # selain kondisi di atas
    print("\nSelamat malam!")


print("\ntetap semangat")
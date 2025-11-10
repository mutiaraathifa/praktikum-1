#Biodata diri
nama=str (input("Nama               : Mutiara Athifa"))
Nim=str(input("NIM                : 2510933016"))
Kelompok=(input("Kelompok           : 8A"))
Asisten_pembimbing=str(input("Asisten Pembimbing : Muhammad Fadhillah Hadi"))

#Biaya yang diketahui
biaya_energi = 1500
biaya_beban = 20000

#Tampilkan nilai AB dan CD
kWh_bulan1 =30
kWh_bulan2 =16

#Hitung total pemakaian kWh dalam 2 bulan tersebut
total_pemakaian_kwh2bulan = kWh_bulan1 + kWh_bulan2

#Hitung biaya energi yang dikeluarkan pada masing-masing bulan
bulan1 = 1500 * kWh_bulan1
bulan2 = 1500 * kWh_bulan1

#Hitung biaya yang dikeluarkan selama 2 bulan sebelum adanya pajak dan biaya administrasi
biaya_sebelum_pajak = biaya_energi * (kWh_bulan1 + kWh_bulan2) + biaya_beban * 2

#Hitung pajak yang dikeluarkan pada total kedua bulan
total_pajak_2bulan = 5/100* biaya_sebelum_pajak + 5/100* biaya_sebelum_pajak

#Hitung biaya administrasi yang dikeluarkan pada total kedua bulan
biaya_administrasi2bulan = 2/100* (bulan1 + bulan2 + biaya_sebelum_pajak + total_pajak_2bulan)

#Hitung total tagihan dari biaya yang dikeluarkan pada total kedua bulan
total_tagihan = bulan1 + bulan2 + biaya_sebelum_pajak + total_pajak_2bulan + biaya_administrasi2bulan

#Output
print(f"1. Nilai AB pada pertama adalah {kWh_bulan1} dan bulan kedua adalah {bulan2}")
print(f"2. total pemakaian kWh dalam 2 bulan adalah {total_pemakaian_kwh2bulan}")
print(f"3. Biaya energi yang dikeluarkan pada bulan pertama adalah {bulan1} dan bulan kedua adalah {bulan2} ")
print(f"4. Biaya yang dikeluarkan selama 2 bulan sebelum adanya pajak dan biaya administrasi adalah {biaya_sebelum_pajak}")
print (f"5. Pajak yang dikeluarkan pada total kedua bulan adalah {total_pajak_2bulan}")
print(f"6. Biaya administrasi yang dikeluarkan pada kedua bulan adalah {biaya_administrasi2bulan}")
print(f"7. Total tagihan yang dikeluarkan dari total kedua bulan adalah {total_tagihan}")
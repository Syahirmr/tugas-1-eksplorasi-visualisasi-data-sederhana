print("=" * 45)
print(" SISTEM REKAP KELAS MACHINE LEARNING ")
print("=" * 45)

# 1. INPUT & VARIABEL
admin = input("Masukkan nama Admin/Dosen: ")
matkul = input("Mata Kuliah: ")

# Kita minta input angka, jadi harus diubah pakai int()
jumlah_mhs = int(input(f"Berapa jumlah mahasiswa di kelas {matkul}? "))

# Bikin list kosong buat nampung data yang mau diinput
list_nama = []
list_nilai = []

print("\n--- MULAI INPUT DATA ---")

# 2. LOOPING & INPUT DINAMIS
# Kita pakai loop sebanyak jumlah mahasiswa yang diinput
for i in range(jumlah_mhs):
    # Menggabungkan teks dan angka pakai koma atau f-string
    nama = input("Nama mahasiswa ke-" + str(i+1) + ": ")
    nilai = float(input("Masukkan nilai " + nama + ": ")) # pakai float biar bisa terima nilai koma
    
    # Masukin data ke dalam list
    list_nama.append(nama)
    list_nilai.append(nilai)

print("\n" + "=" * 45)
print(" SEDANG MEMPROSES DATA... ")
print("=" * 45)

# 3. SET & LIST (Deteksi Input Dobel)
# Kita masukin list nama ke 'set' buat ngebuang nama yang duplikat
nama_unik = set(list_nama)

if len(list_nama) != len(nama_unik):
    print("[!] PERINGATAN: Ada nama mahasiswa yang diinput lebih dari 1 kali!")
else:
    print("[v] Pengecekan nama aman, tidak ada data ganda.")

# 4. NUMBER & MATH (Hitung Statistik)
total_nilai = sum(list_nilai)
rata_rata = total_nilai / jumlah_mhs
rata_rata_bulat = round(rata_rata, 1) # Bulatkan 1 angka di belakang koma

nilai_max = max(list_nilai)
nilai_min = min(list_nilai)

# 5. LOOPING & IF (Cek Kelulusan per orang)
print("\n--- DAFTAR KELULUSAN ---")
for i in range(jumlah_mhs):
    nama_mhs = list_nama[i]
    nilai_mhs = list_nilai[i]
    
    # Logika IF buat nentuin lulus/nggak
    if nilai_mhs >= 75:
        status = "LULUS"
    else:
        status = "REMEDIAL"
        
    print("-", nama_mhs, "(Nilai:", nilai_mhs, ") -> Status:", status)

print("\n--- STATISTIK KELAS ---")
print("Dosen Pengampu :", admin)
print("Total Mahasiswa:", jumlah_mhs)
print("Nilai Tertinggi:", nilai_max)
print("Nilai Terendah :", nilai_min)
print("Rata-rata Kelas:", rata_rata_bulat)

# 6. IF / ELIF / ELSE (Kesimpulan Kelas)
print("\n--- KESIMPULAN ---")
if rata_rata_bulat >= 80:
    print("Kelas GACOR brok! Pertahankan materinya.")
elif rata_rata_bulat >= 60:
    print("Kelas standar, mungkin ada beberapa yang butuh jam tambahan.")
else:
    print("Waduh, nilai kelas anjlok! Dosennya mesti ngulang materi nih.")
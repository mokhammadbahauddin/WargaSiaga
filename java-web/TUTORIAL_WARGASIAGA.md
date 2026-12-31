# Panduan Praktis & Tutorial Lengkap: WargaSiaga
**Sistem Prioritas Penanganan Laporan Fasilitas Umum Berbasis Java Web MVC & MySQL**

> [!NOTE]
> Panduan ini disiapkan khusus untuk memandu pengujian, menjalankan sistem secara lokal, mempraktikkan proses pelaporan warga hingga penanganan satgas, serta panduan komprehensif bagi setiap anggota tim saat menjawab pertanyaan dosen penguji pada sesi sidang Tugas Besar PBO.

---

## 1. Berkas Tutorial & Dokumen Word yang Telah Diterbitkan

Seluruh dokumen Word resmi telah tersedia di folder `Downloads` komputer Anda:

1. [**`Tutorial_WargaSiaga.docx`**](file:///C:/Users/ACER/Downloads/Tutorial_WargaSiaga.docx)  
   *(Panduan Praktis Menjalankan Server, Skenario Penggunaan, Alur Live Demo, dan Jawaban Pertanyaan Dosen per Mahasiswa)*
2. [**`Draft_WargaSiaga.docx`**](file:///C:/Users/ACER/Downloads/Draft_WargaSiaga.docx)  
   *(Draf Panduan Teknis 15 Bagian Lengkap dengan Hierarki Class PBO & Skema MySQL)*
3. [**`Proposal_WargaSiaga_Updated.docx`**](file:///C:/Users/ACER/Downloads/Proposal_WargaSiaga_Updated.docx)  
   *(Proposal Lengkap 15 Bab Sesuai Kerangka Tugas Besar PBO & Pembagian Adil 4 Mahasiswa)*
4. [**`mockup.html`**](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/webapp/mockup.html)  
   *(Prototipe Antarmuka Interaktif Standalone yang dapat dibuka offline)*

---

## 2. Cara Menjalankan Sistem di Komputer Lokal

```mermaid
flowchart LR
    A["1. Nyalakan MySQL (XAMPP / Port 3306)"] --> B["2. Jalankan Apache Tomcat 9 (catalina.bat run)"]
    B --> C["3. Database & Seeder Dibuat Otomatis"]
    C --> D["4. Buka Web Browser di Port 8080"]
```

### Langkah 1: Pastikan MySQL Server Aktif
- Buka **XAMPP Control Panel** dan klik **Start** pada modul **MySQL** (atau pastikan port 3306 aktif).
- *Catatan Penting*: Anda **TIDAK PERLU** membuat database secara manual melalui phpMyAdmin. Mekanisme `DBConnection.initDatabase()` di Java akan membuat database `wargasiaga_db`, seluruh tabel (`issues`, `resolution_history`, `officers`, `citizens`), serta mengisikan data seeder awal secara otomatis saat aplikasi pertama kali dibuka.

### Langkah 2: Jalankan Web Server Apache Tomcat
- Buka Terminal / PowerShell di folder:
  ```powershell
  cd C:\Users\ACER\apache-tomcat-9.0.98\bin
  .\catalina.bat run
  ```
- Tunggu hingga terminal menampilkan log:
  ```
  INFO [main] org.apache.catalina.startup.Catalina.start Server startup in [xxxx] milliseconds
  ```
  *(Server Apache Tomcat 9 saat ini telah berjalan aktif di latar belakang).*

---

## 3. Tautan URL Aplikasi & Akun Pengguna

| Modul Antarmuka | URL Akses di Browser | Hak Akses & Keterangan |
|---|---|---|
| **Portal Pelaporan Warga** | `http://localhost:8080/lapor-warga.jsp` | Akses publik terbuka untuk seluruh masyarakat (tanpa login). Mengisi laporan & live ticket tracking. |
| **Login Petugas Satgas** | `http://localhost:8080/login.jsp` | Halaman login verifikasi untuk tim satuan tugas kelurahan. |
| **Kredensial Default Satgas** | **Username**: `admin`<br>**Password**: `admin123` | Akun demo resmi untuk keperluan pengujian dan presentasi di hadapan dosen. |
| **Dashboard Antrean Prioritas** | `http://localhost:8080/GetAllLaporan` | Pusat komando satgas: daftar masalah terurut otomatis dari prioritas tertinggi. |
| **Interactive Mockup** | `http://localhost:8080/mockup.html` | Prototipe mandiri dengan interaksi penuh tanpa koneksi database. |

---

## 4. Skenario Penggunaan Langkah demi Langkah

### Skenario A: Warga Mengajukan Laporan Kerusakan
1. Buka browser dan akses: `http://localhost:8080/lapor-warga.jsp`.
2. **Pilih Kategori Kerusakan**: Pilih salah satu dari 4 kategori:
   - *Jalan Rusak* $\rightarrow$ Muncul input metrik: **Tingkat Kerusakan Lubang (1-5)**.
   - *Saluran Tersumbat* $\rightarrow$ Muncul input metrik: **Tingkat Sumbatan Aliran (1-5)**.
   - *Sampah Menumpuk* $\rightarrow$ Muncul input metrik: **Volume Tumpukan Sampah (1-5)**.
   - *Lampu Jalan Mati* $\rightarrow$ Muncul input metrik: **Jumlah Titik Lampu Mati**.
3. Isi data pengaduan:
   - **Judul Laporan**: contoh *"Gorong-gorong Mampet Depan Pos RW 05"*.
   - **Lokasi**: contoh *"Jl. Melati RT 03 / RW 05"*.
   - **Nama Pelapor & Nomor WA**: contoh *"Bambang Sudirman"* dan *"081234567890"*.
   - **Urgensi & Dampak**: Pilih *"Darurat"* dan *"Luas"*.
4. Klik **Kirim Laporan Pengaduan**.
5. Sistem akan menghitung skor prioritas seketika menggunakan rumus polimorfis, menyimpannya ke MySQL, dan memunculkan badge notifikasi sukses.

---

### Skenario B: Petugas Satgas Memproses & Mengubah Status
1. Buka `http://localhost:8080/login.jsp`.
2. Masukkan username `admin` dan password `admin123`, lalu klik **Masuk ke Dashboard**.
3. Pada halaman antrean laporan (`display-laporan.jsp`), perhatikan bahwa laporan yang memiliki skor prioritas tertinggi (Badge Merah `TINGGI`) otomatis berada di baris paling atas (*Highest Priority First*).
4. Klik tombol **Tindak Lanjut / Detail** pada laporan yang ingin diproses.
5. Pada halaman `edit-laporan.jsp`:
   - Ubah status dari `MASUK` $\to$ `DIVERIFIKASI` (saat satgas melakukan survei lapangan).
   - Masukkan **Catatan Lapangan**: misal *"Tim survei mengecek debit air di lokasi, material beton siap dikirim besok pagi"*.
   - Klik **Simpan & Perbarui Status**.
6. Status berubah dan sistem secara atomik merekam catatan tersebut ke tabel `resolution_history`.
7. Saat pekerjaan selesai, ulangi langkah di atas dan ubah status menjadi `SELESAI`.

---

### Skenario C: Warga Melacak Progres Secara Transparan (Audit Trail)
1. Warga kembali membuka `http://localhost:8080/lapor-warga.jsp`.
2. Pada bagian bawah form pelaporan atau halaman tracking, warga dapat melihat linimasa (*timeline*) audit penanganan satgas secara transparan:
   - Tanggal dan jam tindakan dilakukan.
   - Nama petugas/satgas yang bertindak.
   - Transisi perubahan status.
   - Catatan progres pekerjaan di lapangan.

---

## 5. Panduan Menjawab Pertanyaan Dosen per Anggota Tim

Saat dosen penguji bertanya: *"Bagian mana yang Anda kerjakan dalam kode Java dan bagaimana penerapan konsep PBO-nya?"*, berikut adalah panduan jawaban resmi untuk masing-masing mahasiswa:

### 👤 Anggota 1 (`[Nama Anggota 1 - NIM 1]`) — Ketua & Modul Kerusakan Jalan
* **File Java**: [`Prioritizable.java`](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/java/com/wargasiaga/model/Prioritizable.java), [`PublicIssue.java`](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/java/com/wargasiaga/model/PublicIssue.java), [`RoadDamage.java`](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/java/com/wargasiaga/model/RoadDamage.java), [`GetAllLaporanServlet.java`](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/java/com/wargasiaga/controller/GetAllLaporanServlet.java).
* **Jawaban Kunci PBO**:
  > *"Saya merancang **Interface Prioritizable** dan **Abstract Class PublicIssue** sebagai cetak biru sistem. Di kelas `PublicIssue`, seluruh atribut bersifat `private` menerapkan **Enkapsulasi**, dengan method abstract seperti `getCategory()` dan `getSpecificMetricValue()`. Saya juga mengimplementasikan subclass **`RoadDamage`** yang melakukan **Polymorphism Overriding** pada `calculatePriority()` dengan menambahkan bonus bobot dari `damageLevel` jalan (1-5). Di lapisan web, saya membuat `GetAllLaporanServlet` untuk menyortir antrean prioritas tertinggi ke terendah secara otomatis."*

---

### 👤 Anggota 2 (`[Nama Anggota 2 - NIM 2]`) — Core Developer Drainase & Portal Warga
* **File Java**: [`DrainageIssue.java`](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/java/com/wargasiaga/model/DrainageIssue.java), [`Citizen.java`](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/java/com/wargasiaga/model/Citizen.java), [`LaporWargaServlet.java`](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/java/com/wargasiaga/controller/LaporWargaServlet.java), [`DBConnection.java`](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/java/com/wargasiaga/util/DBConnection.java).
* **Jawaban Kunci PBO**:
  > *"Saya mengimplementasikan subclass polimorfis **`DrainageIssue`** yang meng-override `calculatePriority()` dengan pengali 5 poin sebagai parameter mitigasi risiko banjir permukiman. Saya juga merancang kelas entitas **`Citizen`** untuk data pelapor. Pada `LaporWargaServlet`, saya menerapkan **Factory Pattern** yang membaca input kategori dari web untuk menginstansiasi objek konkret yang tepat (`new DrainageIssue()`, dll.) sebelum disimpan ke database relasional."*

---

### 👤 Anggota 3 (`[Nama Anggota 3 - NIM 3]`) — Core Developer Sanitasi & Otentikasi Satgas
* **File Java**: [`WasteIssue.java`](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/java/com/wargasiaga/model/WasteIssue.java), [`Officer.java`](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/java/com/wargasiaga/model/Officer.java), [`LoginHandleServlet.java`](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/java/com/wargasiaga/controller/LoginHandleServlet.java), [`OfficerDAO.java`](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/java/com/wargasiaga/dao/OfficerDAO.java).
* **Jawaban Kunci PBO**:
  > *"Saya mengimplementasikan subclass **`WasteIssue`** untuk menangani tumpukan sampah liar dengan bobot metrik `accumulationLevel` (1-5) dan sanitasi lingkungan, serta entitas **`Officer`** dengan method `verifyIssue()`. Di lapisan controller, saya mengimplementasikan `LoginHandleServlet` dan `OfficerDAO` untuk memvalidasi kredensial login satgas dan mengelola siklus keamanan session di dashboard."*

---

### 👤 Anggota 4 (`[Nama Anggota 4 - NIM 4]`) — Core Developer PJU & Audit Trail 4 Status
* **File Java**: [`StreetLightIssue.java`](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/java/com/wargasiaga/model/StreetLightIssue.java), [`ResolutionHistory.java`](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/java/com/wargasiaga/model/ResolutionHistory.java), [`IssueStatus.java`](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/java/com/wargasiaga/model/IssueStatus.java), [`UpdateStatusServlet.java`](file:///C:/Users/ACER/siakad-pbo/java-web/src/main/java/com/wargasiaga/controller/UpdateStatusServlet.java).
* **Jawaban Kunci PBO**:
  > *"Saya mengimplementasikan subclass **`StreetLightIssue`** dengan metrik jumlah lampu penerangan jalan umum (PJU) yang mati guna menekan risiko kriminalitas malam, komponen `PriorityCalculator`, serta entitas **`ResolutionHistory`**. Saya mengendalikan siklus hidup 4 status (`MASUK` -> `DIVERIFIKASI` -> `DIPROSES` -> `SELESAI`) melalui `UpdateStatusServlet` yang secara atomik mencatat riwayat penanganan satgas ke database sehingga tercipta audit trail transparan bagi warga."*

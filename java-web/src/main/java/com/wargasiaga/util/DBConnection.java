package com.wargasiaga.util;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
import java.sql.Statement;

/**
 * Pengelola Koneksi Database MySQL (JDBC).
 * Sesuai Bab 8.3 & Gambar 2 (ERD WargaSiaga).
 * Auto-fallback password "root" / "" dan auto-seed sesuai Mockup UI Bab 9.
 */
public class DBConnection {

    private static final String URL_ROOT = "jdbc:mysql://localhost:3306/?useSSL=false&allowPublicKeyRetrieval=true&serverTimezone=UTC";
    private static final String DB_NAME = "wargasiaga_db";
    private static final String URL_DB = "jdbc:mysql://localhost:3306/" + DB_NAME + "?useSSL=false&allowPublicKeyRetrieval=true&serverTimezone=UTC";
    private static final String USER = "root";
    private static String activePass = "root";

    private static boolean initialized = false;

    static {
        try {
            Class.forName("com.mysql.cj.jdbc.Driver");
        } catch (ClassNotFoundException e) {
            e.printStackTrace();
        }
    }

    public static void main(String[] args) {
        System.out.println("Running initDatabase()...");
        initDatabase();
        System.out.println("Finished initDatabase().");
    }

    public static synchronized Connection getConnection() throws SQLException {
        if (!initialized) {
            initDatabase();
        }
        try {
            return DriverManager.getConnection(URL_DB, USER, activePass);
        } catch (SQLException e) {
            String fallback = "root".equals(activePass) ? "" : "root";
            Connection c = DriverManager.getConnection(URL_DB, USER, fallback);
            activePass = fallback;
            return c;
        }
    }

    public static synchronized void initDatabase() {
        Connection conn = null;
        try {
            try {
                conn = DriverManager.getConnection(URL_ROOT, USER, "root");
                activePass = "root";
            } catch (SQLException ex) {
                conn = DriverManager.getConnection(URL_ROOT, USER, "");
                activePass = "";
            }

            try (Statement stmt = conn.createStatement()) {
                stmt.executeUpdate("CREATE DATABASE IF NOT EXISTS " + DB_NAME);
                stmt.execute("USE " + DB_NAME);

                // Buat tabel officers
                stmt.executeUpdate("CREATE TABLE IF NOT EXISTS officers (" +
                        "id BIGINT AUTO_INCREMENT PRIMARY KEY, " +
                        "username VARCHAR(50) NOT NULL UNIQUE, " +
                        "password VARCHAR(50) NOT NULL, " +
                        "nama_lengkap VARCHAR(100) NOT NULL, " +
                        "nip VARCHAR(50) DEFAULT '198501012010011001', " +
                        "department VARCHAR(100) DEFAULT 'Seksi Trantibum & Sarpras', " +
                        "`rank` VARCHAR(50) DEFAULT 'Koordinator Lapangan'" +
                        ") ENGINE=InnoDB DEFAULT CHARSET=utf8mb4");

                // Cek kolom di tabel issues apakah sudah sesuai ERD Bab 8.3 & Mockup Bab 9
                boolean needRecreate = false;
                try {
                    stmt.executeQuery("SELECT specific_metric_value, waiting_days, dampak FROM issues LIMIT 1");
                } catch (SQLException e) {
                    needRecreate = true;
                }

                if (needRecreate) {
                    stmt.executeUpdate("DROP TABLE IF EXISTS issues");
                }

                // Buat tabel issues (Single Table Inheritance)
                stmt.executeUpdate("CREATE TABLE IF NOT EXISTS issues (" +
                        "id BIGINT AUTO_INCREMENT PRIMARY KEY, " +
                        "judul VARCHAR(200) NOT NULL, " +
                        "lokasi VARCHAR(255) NOT NULL, " +
                        "kategori VARCHAR(50) NOT NULL, " +
                        "nama_pelapor VARCHAR(100) NOT NULL, " +
                        "kontak_pelapor VARCHAR(50) NOT NULL, " +
                        "urgensi VARCHAR(20) NOT NULL, " +
                        "dampak VARCHAR(20) NOT NULL DEFAULT 'Sedang', " +
                        "waiting_days INT NOT NULL DEFAULT 0, " +
                        "specific_metric_value INT NOT NULL DEFAULT 3, " +
                        "deskripsi TEXT, " +
                        "skor_prioritas DOUBLE NOT NULL DEFAULT 0.0, " +
                        "status VARCHAR(20) NOT NULL DEFAULT 'MASUK', " +
                        "catatan_petugas TEXT, " +
                        "created_at DATETIME DEFAULT CURRENT_TIMESTAMP" +
                        ") ENGINE=InnoDB DEFAULT CHARSET=utf8mb4");

                stmt.executeUpdate("CREATE TABLE IF NOT EXISTS resolution_history (" +
                        "id BIGINT AUTO_INCREMENT PRIMARY KEY, " +
                        "issue_id BIGINT NOT NULL, " +
                        "officer_name VARCHAR(100) NOT NULL, " +
                        "status_lama VARCHAR(20) NOT NULL, " +
                        "status_baru VARCHAR(20) NOT NULL, " +
                        "catatan TEXT, " +
                        "waktu DATETIME DEFAULT CURRENT_TIMESTAMP, " +
                        "FOREIGN KEY (issue_id) REFERENCES issues(id) ON DELETE CASCADE" +
                        ") ENGINE=InnoDB DEFAULT CHARSET=utf8mb4");

                // Seed Default Officer jika kosong
                var rsOfficer = stmt.executeQuery("SELECT COUNT(*) FROM officers");
                if (rsOfficer.next() && rsOfficer.getInt(1) == 0) {
                    stmt.executeUpdate("INSERT INTO officers (username, password, nama_lengkap, nip, department, `rank`) VALUES " +
                            "('admin', 'admin123', 'Bpk. Hendro (Satgas Utama)', '198501012010011001', 'Seksi Trantibum & Sarpras', 'Koordinator Lapangan'), " +
                            "('petugas1', 'password123', 'Bpk. Suryono', '198904122015021002', 'Unit Tanggap Cepat RW 03', 'Petugas Lapangan')");
                }

                // Seed Data Laporan Sesuai Mockup UI Bab 9 (Gambar 4 & Gambar 5)
                var rsIssue = stmt.executeQuery("SELECT COUNT(*) FROM issues");
                boolean dataContohBaru = rsIssue.next() && rsIssue.getInt(1) == 0;
                if (dataContohBaru) {
                    // 5 Laporan Utama Mockup Gambar 4 (Skor: 76.8, 71.4, 63.6, 50.9, 24.5)
                    stmt.executeUpdate("INSERT INTO issues (judul, lokasi, kategori, nama_pelapor, kontak_pelapor, urgensi, dampak, waiting_days, specific_metric_value, deskripsi, skor_prioritas, status, catatan_petugas) VALUES " +
                            "('Lubang besar Gang Mawar', 'Jl. Melati, RT 02 / RW 03', 'Jalan Rusak', 'Budi Santoso', '081234567890', 'Tinggi', 'Luas', 7, 4, 'Lubang sekitar 40 cm, sering ada motor terjatuh saat malam hari...', 76.8, 'DIVERIFIKASI', 'Sudah diverifikasi di lapangan oleh tim Trantib, menunggu material aspal cold-mix.'), " +
                            "('Selokan meluap Jl. Kenanga', 'Jl. Kenanga, RT 05 / RW 03', 'Saluran Tersumbat', 'Siti Rahma', '081298765432', 'Tinggi', 'Sedang', 5, 5, 'Saluran air tersumbat endapan sampah dan lumpur, meluap saat hujan.', 71.4, 'MASUK', '-'), " +
                            "('5 lampu PJU mati', 'Gang Dahlia, RT 01 / RW 02', 'Lampu Jalan Mati', 'Agus Supriadi', '085711223344', 'Sedang', 'Sedang', 9, 5, 'Lampu tiang utama padam berurutan, kondisi gang gelap gulita di malam hari.', 63.6, 'DIPROSES', 'Teknisi PJU sedang memeriksa instalasi kabel dan fitting lampu.'), " +
                            "('Sampah menumpuk di bantaran sungai', 'Bantaran Sungai, RT 04 / RW 01', 'Sampah Menumpuk', 'Dewi Lestari', '087812341234', 'Sedang', 'Sedang', 3, 4, 'Pembuangan sampah liar menumpuk di pinggir tanggul kali, aroma menyengat.', 50.9, 'MASUK', '-'), " +
                            "('Tong sampah RT penuh', 'Pos Ronda, RT 03 / RW 02', 'Sampah Menumpuk', 'Hendra Wijaya', '081399887766', 'Rendah', 'Lokal', 1, 2, 'Tempat penampungan sampah sementara RT penuh, minta dijadwalkan angkut.', 24.5, 'MASUK', '-')");

                    // Seed sisa laporan untuk mencapai Statistik Mockup Gambar 5:
                    // Total Laporan: 42 | Masuk: 15 | Sedang Diproses: 12 | Selesai: 15
                    // Saat ini: Masuk = 3, Diproses = 1, Diverifikasi = 1 (kita hitung sbg aktif/masuk), Selesai = 0.
                    // Tambahkan 11 Masuk, 11 Diproses, 15 Selesai agar total pas 42:
                    
                    // 11 Laporan Status MASUK
                    stmt.executeUpdate("INSERT INTO issues (judul, lokasi, kategori, nama_pelapor, kontak_pelapor, urgensi, dampak, waiting_days, specific_metric_value, deskripsi, skor_prioritas, status, catatan_petugas) VALUES " +
                            "('Paving amblas jalan lingkungan', 'RT 02 / RW 03', 'Jalan Rusak', 'Rahmat', '0812000001', 'Tinggi', 'Sedang', 4, 3, 'Paving jalan amblas', 61.2, 'MASUK', '-'), " +
                            "('Drainase tersumbat potongan bambu', 'RT 06 / RW 03', 'Saluran Tersumbat', 'Farhan', '0812000002', 'Sedang', 'Sedang', 3, 3, 'Air tidak mengalir', 53.4, 'MASUK', '-'), " +
                            "('Sampah dedaunan dan dahan kering', 'RT 01 / RW 03', 'Sampah Menumpuk', 'Sri Wahyuni', '0812000003', 'Rendah', 'Sedang', 2, 2, 'Sisa pemangkasan pohon', 34.6, 'MASUK', '-'), " +
                            "('Bohlam lampu jalan kedip-kedip', 'RT 04 / RW 02', 'Lampu Jalan Mati', 'Dimas', '0812000004', 'Rendah', 'Lokal', 3, 1, 'Lampu tiang kedip', 26.8, 'MASUK', '-'), " +
                            "('Aspal retak buaya gang utama', 'RT 03 / RW 01', 'Jalan Rusak', 'Iwan', '0812000005', 'Sedang', 'Sedang', 6, 2, 'Retak-retak berpotensi lubang', 51.7, 'MASUK', '-'), " +
                            "('Endapan pasir di gorong-gorong', 'RT 07 / RW 03', 'Saluran Tersumbat', 'Nurul', '0812000006', 'Sedang', 'Sedang', 4, 4, 'Gorong-gorong dangkal', 57.1, 'MASUK', '-'), " +
                            "('Karung sampah liar di lahan kosong', 'RT 05 / RW 01', 'Sampah Menumpuk', 'Eko', '0812000007', 'Sedang', 'Lokal', 2, 3, 'Tumpukan kantong sampah', 39.8, 'MASUK', '-'), " +
                            "('Lampu PJU mati tikungan barat', 'RT 02 / RW 02', 'Lampu Jalan Mati', 'Yudi', '0812000008', 'Tinggi', 'Sedang', 5, 2, 'Tikungan bahaya gelap', 64.9, 'MASUK', '-'), " +
                            "('Tutup selokan pecah terinjak mobil', 'RT 01 / RW 03', 'Saluran Tersumbat', 'Bambang', '0812000009', 'Tinggi', 'Lokal', 3, 3, 'Tutup cor rusak', 55.4, 'MASUK', '-'), " +
                            "('Bak sampah TPS RW meluber', 'RT 04 / RW 03', 'Sampah Menumpuk', 'Lestari', '0812000010', 'Tinggi', 'Luas', 2, 4, 'TPS bau ke pemukiman', 67.2, 'MASUK', '-'), " +
                            "('Jalan berbatu tajam pasca galian pipa', 'RT 08 / RW 03', 'Jalan Rusak', 'Aris', '0812000011', 'Sedang', 'Luas', 4, 3, 'Bekas galian belum diaspal', 57.9, 'MASUK', '-')");

                    // 11 Laporan Status DIPROSES
                    stmt.executeUpdate("INSERT INTO issues (judul, lokasi, kategori, nama_pelapor, kontak_pelapor, urgensi, dampak, waiting_days, specific_metric_value, deskripsi, skor_prioritas, status, catatan_petugas) VALUES " +
                            "('Gorong-gorong mampet dekat musholla', 'RT 03 / RW 03', 'Saluran Tersumbat', 'Haji Ridwan', '0812111001', 'Tinggi', 'Sedang', 6, 4, 'Air tergenang saat sholat', 66.7, 'DIPROSES', 'Petugas sedang menyedot endapan lumpur.'), " +
                            "('Jalan longsor bibir parit', 'RT 05 / RW 02', 'Jalan Rusak', 'Sugeng', '0812111002', 'Darurat', 'Sedang', 2, 5, 'Bibir jalan runtuh', 81.1, 'DIPROSES', 'Pemasangan cerucuk bambu dan karung pasir pengaman.'), " +
                            "('2 Lampu PJU depan pos kamling mati', 'RT 02 / RW 01', 'Lampu Jalan Mati', 'Joko', '0812111003', 'Sedang', 'Lokal', 8, 2, 'Pos jaga gelap', 46.8, 'DIPROSES', 'Kabel putus sedang disambung ulang.'), " +
                            "('Tumpukan puing bangunan gang sempit', 'RT 04 / RW 03', 'Sampah Menumpuk', 'Anisa', '0812111004', 'Sedang', 'Sedang', 5, 3, 'Puing halangi gerobak', 53.9, 'DIPROSES', 'Truk kelurahan menuju lokasi.'), " +
                            "('Pondasi jembatan gang retak', 'RT 01 / RW 02', 'Jalan Rusak', 'Kurnia', '0812111005', 'Tinggi', 'Luas', 8, 4, 'Retak struktur jembatan', 78.5, 'DIPROSES', 'Tim teknis dinas PU sedang inspeksi.'), " +
                            "('Selokan tersumbat plastik pasar', 'RT 06 / RW 01', 'Saluran Tersumbat', 'Wawan', '0812111006', 'Sedang', 'Luas', 4, 4, 'Sumbatan dekat area pasar', 61.4, 'DIPROSES', 'Pengerukan bersama warga kerja bakti.'), " +
                            "('Lampu jalan mati dekat sekolah', 'RT 03 / RW 02', 'Lampu Jalan Mati', 'Maya Anggraini, S.Pd.', '0812111007', 'Tinggi', 'Luas', 4, 3, 'Siswa pulang sore gelap', 68.6, 'DIPROSES', 'Penggantian lampu LED hemat energi.'), " +
                            "('Sampah pasar tumpah ke jalan', 'RT 02 / RW 01', 'Sampah Menumpuk', 'Harto', '0812111008', 'Tinggi', 'Sedang', 3, 5, 'Sampah bau menyengat', 67.9, 'DIPROSES', 'Penyemprotan disinfektan dan pengangkutan.'), " +
                            "('Jalan ambles pipa PDAM bocor', 'RT 05 / RW 03', 'Jalan Rusak', 'Taufik', '0812111009', 'Tinggi', 'Sedang', 5, 4, 'Air mancur dari bawah aspal', 69.4, 'DIPROSES', 'Koordinasi tim PDAM sedang perbaikan pipa.'), " +
                            "('Saluran drainase tertutup semen cor', 'RT 07 / RW 02', 'Saluran Tersumbat', 'Roni', '0812111010', 'Sedang', 'Sedang', 7, 3, 'Bekas renovasi rumah warga', 57.5, 'DIPROSES', 'Teguran pemilik rumah dan pembongkaran.'), " +
                            "('Lampu PJU padam sepanjang jalan makam', 'RT 09 / RW 03', 'Lampu Jalan Mati', 'Kardi', '0812111011', 'Tinggi', 'Sedang', 7, 4, 'Malam sangat seram dan gelap', 70.5, 'DIPROSES', 'Pengecekan trafo dan timer otomatis.')");

                    // 15 Laporan Status SELESAI
                    stmt.executeUpdate("INSERT INTO issues (judul, lokasi, kategori, nama_pelapor, kontak_pelapor, urgensi, dampak, waiting_days, specific_metric_value, deskripsi, skor_prioritas, status, catatan_petugas) VALUES " +
                            "('Lubang aspal depan pos RW', 'RT 01 / RW 03', 'Jalan Rusak', 'Agus Sunarto (Ketua RW 03)', '0812222001', 'Tinggi', 'Luas', 1, 4, 'Lubang depan kantor RW', 67.8, 'SELESAI', 'Telah ditambal aspal hotmix rapi.'), " +
                            "('Selokan depan TK Pertiwi mampet', 'RT 02 / RW 03', 'Saluran Tersumbat', 'Retno Wulandari', '0812222002', 'Tinggi', 'Sedang', 2, 4, 'Bau busuk ganggu belajar', 64.1, 'SELESAI', 'Normal kembali pasca pembersihan sedimen.'), " +
                            "('Sampah ranting pohon tumbang', 'RT 04 / RW 02', 'Sampah Menumpuk', 'Suyanto', '0812222003', 'Sedang', 'Lokal', 1, 3, 'Ranting tutup separuh jalan', 36.8, 'SELESAI', 'Dibersihkan DLH dalam 4 jam.'), " +
                            "('Lampu PJU mati tikungan masjid', 'RT 03 / RW 01', 'Lampu Jalan Mati', 'Ustadz Ahmad', '0812222004', 'Sedang', 'Sedang', 2, 2, 'Jamaah sholat subuh gelap', 47.6, 'SELESAI', 'Ganti trafo dan lampu baru, nyala terang.'), " +
                            "('Penutup gorong-gorong besi bergeser', 'RT 05 / RW 03', 'Saluran Tersumbat', 'Danang', '0812222005', 'Tinggi', 'Lokal', 1, 3, 'Bisa jebol terinjak truk', 51.8, 'SELESAI', 'Di las dan dikunci cor kuat.'), " +
                            "('Jalan bergelombang depan gardu', 'RT 02 / RW 02', 'Jalan Rusak', 'Bagas', '0812222006', 'Sedang', 'Sedang', 3, 3, 'Motor sering oleng', 53.4, 'SELESAI', 'Perataan permukaan jalan selesai.'), " +
                            "('Tong sampah taman RW rusak', 'RT 06 / RW 03', 'Sampah Menumpuk', 'Fitri', '0812222007', 'Rendah', 'Lokal', 1, 2, 'Ember tong sampah bolong', 24.5, 'SELESAI', 'Diganti 2 unit tong pilah baru.'), " +
                            "('Kabel lampu jalan menjuntai', 'RT 01 / RW 01', 'Lampu Jalan Mati', 'Gunawan', '0812222008', 'Tinggi', 'Sedang', 1, 3, 'Bahaya kesetrum warga', 61.8, 'SELESAI', 'Kabel dinaikkan dan diisolasi aman.'), " +
                            "('Drainase tersumbat sampah plastik hajatan', 'RT 04 / RW 01', 'Saluran Tersumbat', 'Salim', '0812222009', 'Sedang', 'Sedang', 2, 3, 'Sisa pesta warga', 51.6, 'SELESAI', 'Dibersihkan oleh tim PPSU kelurahan.'), " +
                            "('Aspal terkelupas dekat lapangan', 'RT 03 / RW 03', 'Jalan Rusak', 'Wahyu', '0812222010', 'Sedang', 'Luas', 2, 3, 'Terkikis hujan deras', 54.3, 'SELESAI', 'Telah dilapisi aspal baru.'), " +
                            "('Timbunan sampah pasar kaget', 'RT 07 / RW 03', 'Sampah Menumpuk', 'Endang', '0812222011', 'Tinggi', 'Sedang', 1, 4, 'Sisa jualan minggu pagi', 62.9, 'SELESAI', 'Diangkut 1 armada truk sampah.'), " +
                            "('Tiang lampu PJU miring ditabrak gerobak', 'RT 02 / RW 03', 'Lampu Jalan Mati', 'Slamet', '0812222012', 'Tinggi', 'Lokal', 1, 3, 'Tiang doyong ke jalan', 55.4, 'SELESAI', 'Tiang diluruskan dan dicor ulang.'), " +
                            "('Sedimen pasir penutup tali air', 'RT 05 / RW 01', 'Saluran Tersumbat', 'Tri', '0812222013', 'Rendah', 'Lokal', 2, 2, 'Tali air jalan tertutup', 27.6, 'SELESAI', 'Pengerukan manual selesai.'), " +
                            "('Paving lepas sekitar taman baca', 'RT 01 / RW 02', 'Jalan Rusak', 'Dian', '0812222014', 'Rendah', 'Lokal', 3, 2, 'Anak-anak tersandung', 30.4, 'SELESAI', 'Paving dipasang kembali rapi.'), " +
                            "('Lampu taman RW mati', 'RT 08 / RW 03', 'Lampu Jalan Mati', 'Mulyono', '0812222015', 'Rendah', 'Sedang', 2, 2, 'Taman malam hari remang', 39.6, 'SELESAI', 'Bohlam diganti lampu LED 40W.')");
                }

                // Data contoh: tanggal lapor disesuaikan dengan lama tunggunya (sekali saja, saat baru diisi)
                if (dataContohBaru) {
                    stmt.executeUpdate("UPDATE issues SET created_at = DATE_SUB(UTC_TIMESTAMP(), INTERVAL waiting_days DAY)");
                }

                initialized = true;
                System.out.println("[DBConnection] Inisialisasi basis data wargasiaga_db berhasil!");
            }
        } catch (SQLException e) {
            System.err.println("[DBConnection] Gagal inisialisasi basis data: " + e.getMessage());
        } finally {
            if (conn != null) {
                try { conn.close(); } catch (SQLException ignored) {}
            }
        }
    }
}

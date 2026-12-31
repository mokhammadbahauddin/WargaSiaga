-- WargaSiaga: skema database dan data contoh
-- Aplikasi membuat database ini sendiri saat pertama dijalankan.
-- File ini untuk dikumpulkan atau cadangan. Impor hanya kalau database wargasiaga_db belum ada.

CREATE DATABASE IF NOT EXISTS wargasiaga_db DEFAULT CHARACTER SET utf8mb4;
USE wargasiaga_db;


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `officers` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `username` varchar(50) NOT NULL,
  `password` varchar(50) NOT NULL,
  `nama_lengkap` varchar(100) NOT NULL,
  `nip` varchar(50) DEFAULT '198501012010011001',
  `department` varchar(100) DEFAULT 'Seksi Trantibum & Sarpras',
  `rank` varchar(50) DEFAULT 'Koordinator Lapangan',
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

INSERT INTO `officers` (`id`, `username`, `password`, `nama_lengkap`, `nip`, `department`, `rank`) VALUES (1,'admin','admin123','Bpk. Hendro (Satgas Utama)','198501012010011001','Seksi Trantibum & Sarpras','Koordinator Lapangan'),
(2,'petugas1','password123','Bpk. Suryono','198904122015021002','Unit Tanggap Cepat RW 03','Petugas Lapangan');
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `issues` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `judul` varchar(200) NOT NULL,
  `lokasi` varchar(255) NOT NULL,
  `kategori` varchar(50) NOT NULL,
  `nama_pelapor` varchar(100) NOT NULL,
  `kontak_pelapor` varchar(50) NOT NULL,
  `urgensi` varchar(20) NOT NULL,
  `dampak` varchar(20) NOT NULL DEFAULT 'Sedang',
  `waiting_days` int(11) NOT NULL DEFAULT 0,
  `specific_metric_value` int(11) NOT NULL DEFAULT 3,
  `deskripsi` text DEFAULT NULL,
  `skor_prioritas` double NOT NULL DEFAULT 0,
  `status` varchar(20) NOT NULL DEFAULT 'MASUK',
  `catatan_petugas` text DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp(),
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=43 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

INSERT INTO `issues` (`id`, `judul`, `lokasi`, `kategori`, `nama_pelapor`, `kontak_pelapor`, `urgensi`, `dampak`, `waiting_days`, `specific_metric_value`, `deskripsi`, `skor_prioritas`, `status`, `catatan_petugas`, `created_at`) VALUES (1,'Lubang besar Gang Mawar','Jl. Melati, RT 02 / RW 03','Jalan Rusak','Budi Santoso','081234567890','Tinggi','Luas',7,4,'Lubang sekitar 40 cm, sering ada motor terjatuh saat malam hari...',76.8,'DIVERIFIKASI','Sudah diverifikasi di lapangan oleh tim Trantib, menunggu material aspal cold-mix.','2026-12-20 06:36:51'),
(2,'Selokan meluap Jl. Kenanga','Jl. Kenanga, RT 05 / RW 03','Saluran Tersumbat','Siti Rahma','081298765432','Tinggi','Sedang',5,5,'Saluran air tersumbat endapan sampah dan lumpur, meluap saat hujan.',71.4,'MASUK','-','2026-12-22 06:36:51'),
(3,'5 lampu PJU mati','Gang Dahlia, RT 01 / RW 02','Lampu Jalan Mati','Agus Supriadi','085711223344','Sedang','Sedang',9,5,'Lampu tiang utama padam berurutan, kondisi gang gelap gulita di malam hari.',63.6,'DIPROSES','Teknisi PJU sedang memeriksa instalasi kabel dan fitting lampu.','2026-12-18 06:36:51'),
(4,'Sampah menumpuk di bantaran sungai','Bantaran Sungai, RT 04 / RW 01','Sampah Menumpuk','Dewi Lestari','087812341234','Sedang','Sedang',3,4,'Pembuangan sampah liar menumpuk di pinggir tanggul kali, aroma menyengat.',50.9,'MASUK','-','2026-12-24 06:36:51'),
(5,'Tong sampah RT penuh','Pos Ronda, RT 03 / RW 02','Sampah Menumpuk','Hendra Wijaya','081399887766','Rendah','Lokal',1,2,'Tempat penampungan sampah sementara RT penuh, minta dijadwalkan angkut.',24.5,'MASUK','-','2026-12-26 06:36:51'),
(6,'Paving amblas jalan lingkungan','RT 02 / RW 03','Jalan Rusak','Rahmat','0812000001','Tinggi','Sedang',4,3,'Paving jalan amblas',60.6,'MASUK','-','2026-12-23 06:36:51'),
(7,'Drainase tersumbat potongan bambu','RT 06 / RW 03','Saluran Tersumbat','Farhan','0812000002','Sedang','Sedang',3,3,'Air tidak mengalir',51.9,'MASUK','-','2026-12-24 06:36:51'),
(8,'Sampah dedaunan dan dahan kering','RT 01 / RW 03','Sampah Menumpuk','Sri Wahyuni','0812000003','Rendah','Sedang',2,2,'Sisa pemangkasan pohon',35.1,'MASUK','-','2026-12-25 06:36:51'),
(9,'Bohlam lampu jalan kedip-kedip','RT 04 / RW 02','Lampu Jalan Mati','Dimas','0812000004','Rendah','Lokal',3,1,'Lampu tiang kedip',26.1,'MASUK','-','2026-12-24 06:36:51'),
(10,'Aspal retak buaya gang utama','RT 03 / RW 01','Jalan Rusak','Iwan','0812000005','Sedang','Sedang',6,2,'Retak-retak berpotensi lubang',52.2,'MASUK','-','2026-12-21 06:36:51'),
(11,'Endapan pasir di gorong-gorong','RT 07 / RW 03','Saluran Tersumbat','Nurul','0812000006','Sedang','Sedang',4,4,'Gorong-gorong dangkal',56.6,'MASUK','-','2026-12-23 06:36:51'),
(12,'Karung sampah liar di lahan kosong','RT 05 / RW 01','Sampah Menumpuk','Eko','0812000007','Sedang','Lokal',2,3,'Tumpukan kantong sampah',38.3,'MASUK','-','2026-12-25 06:36:51'),
(13,'Lampu PJU mati tikungan barat','RT 02 / RW 02','Lampu Jalan Mati','Yudi','0812000008','Tinggi','Sedang',5,2,'Tikungan bahaya gelap',60.4,'MASUK','-','2026-12-22 06:36:51'),
(14,'Tutup selokan pecah terinjak mobil','RT 01 / RW 03','Saluran Tersumbat','Bambang','0812000009','Tinggi','Lokal',3,3,'Tutup cor rusak',53.1,'MASUK','-','2026-12-24 06:36:51'),
(15,'Bak sampah TPS RW meluber','RT 04 / RW 03','Sampah Menumpuk','Lestari','0812000010','Tinggi','Luas',2,4,'TPS bau ke pemukiman',67.8,'MASUK','-','2026-12-25 06:36:51'),
(16,'Jalan berbatu tajam pasca galian pipa','RT 08 / RW 03','Jalan Rusak','Aris','0812000011','Sedang','Luas',4,3,'Bekas galian belum diaspal',59.4,'MASUK','-','2026-12-23 06:36:51'),
(17,'Gorong-gorong mampet dekat musholla','RT 03 / RW 03','Saluran Tersumbat','Haji Ridwan','0812111001','Tinggi','Sedang',6,4,'Air tergenang saat sholat',70.2,'DIPROSES','Petugas sedang menyedot endapan lumpur.','2026-12-21 06:36:51'),
(18,'Jalan longsor bibir parit','RT 05 / RW 02','Jalan Rusak','Sugeng','0812111002','Darurat','Sedang',2,5,'Bibir jalan runtuh',71.1,'DIPROSES','Pemasangan cerucuk bambu dan karung pasir pengaman.','2026-12-25 06:36:51'),
(19,'2 Lampu PJU depan pos kamling mati','RT 02 / RW 01','Lampu Jalan Mati','Joko','0812111003','Sedang','Lokal',8,2,'Pos jaga gelap',47,'DIPROSES','Kabel putus sedang disambung ulang.','2026-12-19 06:36:51'),
(20,'Tumpukan puing bangunan gang sempit','RT 04 / RW 03','Sampah Menumpuk','Anisa','0812111004','Sedang','Sedang',5,3,'Puing halangi gerobak',52.4,'DIPROSES','Truk kelurahan menuju lokasi.','2026-12-22 06:36:51'),
(21,'Pondasi jembatan gang retak','RT 01 / RW 02','Jalan Rusak','Kurnia','0812111005','Tinggi','Luas',8,4,'Retak struktur jembatan',78.5,'DIPROSES','Tim teknis dinas PU sedang inspeksi.','2026-12-19 06:36:51'),
(22,'Selokan tersumbat plastik pasar','RT 06 / RW 01','Saluran Tersumbat','Wawan','0812111006','Sedang','Luas',4,4,'Sumbatan dekat area pasar',65.4,'DIPROSES','Pengerukan bersama warga kerja bakti.','2026-12-23 06:36:51'),
(23,'Lampu jalan mati dekat sekolah','RT 03 / RW 02','Lampu Jalan Mati','Maya Anggraini, S.Pd.','0812111007','Tinggi','Luas',4,3,'Siswa pulang sore gelap',69.4,'DIPROSES','Penggantian lampu LED hemat energi.','2026-12-23 06:36:51'),
(24,'Sampah pasar tumpah ke jalan','RT 02 / RW 01','Sampah Menumpuk','Harto','0812111008','Tinggi','Sedang',3,5,'Sampah bau menyengat',62.9,'DIPROSES','Penyemprotan disinfektan dan pengangkutan.','2026-12-24 06:36:51'),
(25,'Jalan ambles pipa PDAM bocor','RT 05 / RW 03','Jalan Rusak','Taufik','0812111009','Tinggi','Sedang',5,4,'Air mancur dari bawah aspal',64.4,'DIPROSES','Koordinasi tim PDAM sedang perbaikan pipa.','2026-12-22 06:36:51'),
(26,'Saluran drainase tertutup semen cor','RT 07 / RW 02','Saluran Tersumbat','Roni','0812111010','Sedang','Sedang',7,3,'Bekas renovasi rumah warga',59,'DIPROSES','Teguran pemilik rumah dan pembongkaran.','2026-12-20 06:36:51'),
(27,'Lampu PJU padam sepanjang jalan makam','RT 09 / RW 03','Lampu Jalan Mati','Kardi','0812111011','Tinggi','Sedang',7,4,'Malam sangat seram dan gelap',68,'DIPROSES','Pengecekan trafo dan timer otomatis.','2026-12-20 06:36:51'),
(28,'Lubang aspal depan pos RW','RT 01 / RW 03','Jalan Rusak','Agus Sunarto (Ketua RW 03)','0812222001','Tinggi','Luas',1,4,'Lubang depan kantor RW',66,'SELESAI','Telah ditambal aspal hotmix rapi.','2026-12-26 06:36:51'),
(29,'Selokan depan TK Pertiwi mampet','RT 02 / RW 03','Saluran Tersumbat','Retno Wulandari','0812222002','Tinggi','Sedang',2,4,'Bau busuk ganggu belajar',63.1,'SELESAI','Normal kembali pasca pembersihan sedimen.','2026-12-25 06:36:51'),
(30,'Sampah ranting pohon tumbang','RT 04 / RW 02','Sampah Menumpuk','Suyanto','0812222003','Sedang','Lokal',1,3,'Ranting tutup separuh jalan',36.5,'SELESAI','Dibersihkan DLH dalam 4 jam.','2026-12-26 06:36:51'),
(31,'Lampu PJU mati tikungan masjid','RT 03 / RW 01','Lampu Jalan Mati','Ustadz Ahmad','0812222004','Sedang','Sedang',2,2,'Jamaah sholat subuh gelap',45.1,'SELESAI','Ganti trafo dan lampu baru, nyala terang.','2026-12-25 06:36:51'),
(32,'Penutup gorong-gorong besi bergeser','RT 05 / RW 03','Saluran Tersumbat','Danang','0812222005','Tinggi','Lokal',1,3,'Bisa jebol terinjak truk',49.5,'SELESAI','Di las dan dikunci cor kuat.','2026-12-26 06:36:51'),
(33,'Jalan bergelombang depan gardu','RT 02 / RW 02','Jalan Rusak','Bagas','0812222006','Sedang','Sedang',3,3,'Motor sering oleng',48.9,'SELESAI','Perataan permukaan jalan selesai.','2026-12-24 06:36:51'),
(34,'Tong sampah taman RW rusak','RT 06 / RW 03','Sampah Menumpuk','Fitri','0812222007','Rendah','Lokal',1,2,'Ember tong sampah bolong',24.5,'SELESAI','Diganti 2 unit tong pilah baru.','2026-12-26 06:36:51'),
(35,'Kabel lampu jalan menjuntai','RT 01 / RW 01','Lampu Jalan Mati','Gunawan','0812222008','Tinggi','Sedang',1,3,'Bahaya kesetrum warga',55.3,'SELESAI','Kabel dinaikkan dan diisolasi aman.','2026-12-26 06:36:51'),
(36,'Drainase tersumbat sampah plastik hajatan','RT 04 / RW 01','Saluran Tersumbat','Salim','0812222009','Sedang','Sedang',2,3,'Sisa pesta warga',50.1,'SELESAI','Dibersihkan oleh tim PPSU kelurahan.','2026-12-25 06:36:51'),
(37,'Aspal terkelupas dekat lapangan','RT 03 / RW 03','Jalan Rusak','Wahyu','0812222010','Sedang','Luas',2,3,'Terkikis hujan deras',55.8,'SELESAI','Telah dilapisi aspal baru.','2026-12-25 06:36:51'),
(38,'Timbunan sampah pasar kaget','RT 07 / RW 03','Sampah Menumpuk','Endang','0812222011','Tinggi','Sedang',1,4,'Sisa jualan minggu pagi',57.3,'SELESAI','Diangkut 1 armada truk sampah.','2026-12-26 06:36:51'),
(39,'Tiang lampu PJU miring ditabrak gerobak','RT 02 / RW 03','Lampu Jalan Mati','Slamet','0812222012','Tinggi','Lokal',1,3,'Tiang doyong ke jalan',46.5,'SELESAI','Tiang diluruskan dan dicor ulang.','2026-12-26 06:36:51'),
(40,'Sedimen pasir penutup tali air','RT 05 / RW 01','Saluran Tersumbat','Tri','0812222013','Rendah','Lokal',2,2,'Tali air jalan tertutup',28.3,'SELESAI','Pengerukan manual selesai.','2026-12-25 06:36:51'),
(41,'Paving lepas sekitar taman baca','RT 01 / RW 02','Jalan Rusak','Dian','0812222014','Rendah','Lokal',3,2,'Anak-anak tersandung',28.1,'SELESAI','Paving dipasang kembali rapi.','2026-12-24 06:36:51'),
(42,'Lampu taman RW mati','RT 08 / RW 03','Lampu Jalan Mati','Mulyono','0812222015','Rendah','Sedang',2,2,'Taman malam hari remang',35.1,'SELESAI','Bohlam diganti lampu LED 40W.','2026-12-25 06:36:51');
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `resolution_history` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `issue_id` bigint(20) NOT NULL,
  `officer_name` varchar(100) NOT NULL,
  `status_lama` varchar(20) NOT NULL,
  `status_baru` varchar(20) NOT NULL,
  `catatan` text DEFAULT NULL,
  `waktu` datetime DEFAULT current_timestamp(),
  PRIMARY KEY (`id`),
  KEY `issue_id` (`issue_id`),
  CONSTRAINT `resolution_history_ibfk_1` FOREIGN KEY (`issue_id`) REFERENCES `issues` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;


-- Tanggal lapor data contoh dihitung mundur dari saat impor, supaya lama tunggunya sesuai
UPDATE issues SET created_at = DATE_SUB(UTC_TIMESTAMP(), INTERVAL waiting_days DAY);

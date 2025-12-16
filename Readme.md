# Proyek SOLID OOP Python
## Mata Kuliah
**[INF2143] – Pemrograman Berorientasi Objek (OOP)**
**Pertemuan 12: Dokumentasi dan Version Control**

---
## Deskripsi Proyek
Proyek ini mendemonstrasikan implementasi **prinsip SOLID** pada bahasa **Python** dalam sebuah **sistem checkout sederhana**.
Fokus utama proyek:
* Menerapkan **SRP (Single Responsibility Principle)**
* Menerapkan **OCP (Open–Closed Principle)**
* Menerapkan **DIP (Dependency Inversion Principle)**
* Menggunakan **Abstraction (Interface)**
* Menerapkan **Dependency Injection**
* Menambahkan **logging** sebagai praktik dokumentasi dan monitoring

---

## Struktur File

project/
│
├── refactor_solid.py   # Kode utama (sudah direfaktor + logging)
└── Tugas_mandiri.py  # kode utama (sudah direfaktor + logging)
|__ README.md   # Dokumentasi proyek

---
## Prinsip SOLID yang Diterapkan
### 1. Single Responsibility Principle (SRP)
Setiap kelas hanya memiliki **satu tanggung jawab**:
* `Order` -> Menyimpan data pesanan
* `CreditCardProcessor`, `QrisProcessor` -> Memproses pembayaran
* `EmailNotifier` -> Mengirim notifikasi
* `CheckoutService` -> Mengkoordinasi proses checkout

---
### 2. Open–Closed Principle (OCP)
Sistem **terbuka untuk ekstensi, tertutup untuk modifikasi**.
Contoh:
* Penambahan metode pembayaran **QRIS** dilakukan dengan membuat kelas baru `QrisProcessor`
* Tidak ada perubahan pada kode `CheckoutService`

---

### 3. Dependency Inversion Principle (DIP)
* `CheckoutService` **tidak bergantung pada kelas konkret**
* Bergantung pada **abstraksi (interface)**:
  * `IPaymentProcessor`
  * `INotificationService`
Dependency di-*inject* melalui constructor (**Dependency Injection**).

---
## Abstraction (Interface)
### Interface Pembayaran
```python
class IPaymentProcessor(ABC):
    @abstractmethod
    def process(self, order: Order) -> bool:
        pass
```
### Interface Notifikasi
```python
class INotificationService(ABC):
    @abstractmethod
    def send(self, order: Order):
        pass
```
---

## Logging
Aplikasi menggunakan modul `logging` Python untuk mencatat proses:
* Memulai checkout
* Proses pembayaran
* Pengiriman notifikasi
* Status akhir pesanan
Konfigurasi logging:
```python
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(name)s - %(message)s'
)
```
---

## Cara Menjalankan Program
### 1. Pastikan Python 3.x Terinstal
Cek versi Python:
```bash
python --version
```

### 2. Jalankan Program
```bash
python refactor_solid.py
```
---

## Contoh Skenario Program
### Skenario 1: Pembayaran Credit Card
* Customer: Andi
* Total: 500.000
* Metode: Credit Card
### Skenario 2: Pembayaran QRIS (OCP)
* Customer: Budi
* Total: 100.000
* Metode: QRIS (tanpa mengubah kode lama)
---

## Contoh Output (Ringkas)
```
INFO - Memulai checkout untuk Andi. Total: 500000
INFO - Memproses pembayaran via Credit Card
INFO - Mengirim email konfirmasi ke Andi
INFO - Checkout sukses. Status pesanan: PAID
```
---

## Kesimpulan
Proyek ini menunjukkan bahwa:
* Prinsip **SOLID** membuat kode lebih **fleksibel, mudah dikembangkan, dan mudah dirawat**
* Penambahan fitur baru dapat dilakukan tanpa merusak kode lama
* Penggunaan **abstraksi dan dependency injection** meningkatkan kualitas desain sistem
---

## Version Control
Kode dikelola menggunakan **Git**.
Riwayat perubahan dapat dilihat melalui **GitHub Commit History**.

---

## Modul Tambahan: Notification Service (SOLID)
### Ringkasan Singkat
Modul ini melengkapi sistem checkout dengan **layanan notifikasi** yang juga menerapkan **SRP, OCP, dan DIP**.

---

### Hubungan dengan Kode Checkout
* Pada sistem checkout sebelumnya, notifikasi diwakili oleh `INotificationService` dan `EmailNotifier`.
* Modul ini adalah **versi lebih generik & reusable** untuk notifikasi.
* Keduanya **konsisten secara desain**: sama-sama bergantung pada **abstraksi** dan menggunakan **Dependency Injection**.

---

### Prinsip SOLID (Singkat)
* **SRP**: Setiap kelas pengirim (`WhatsAppSender`, `EmailSender`, `SmsSender`, `TelegramSender`) hanya bertugas **mengirim pesan**.
* **OCP**: Penambahan kanal baru (misalnya `TelegramSender`) **tanpa mengubah kode lama**.
* **DIP**: `NotificationService` bergantung pada interface `INotificationSender`, bukan implementasi konkret.
---

### Alur Singkat Program
```
NotificationService
INotificationSender (interface)
WhatsApp / Email / SMS / Telegram
```

---
### Contoh Penggunaan (Inti)
```python
service = NotificationService(WhatsAppSender())
service.send_notification("Andi", "Pesanan Anda sedang diproses.")
```
---

### Kesimpulan
Jika digabung dengan **CheckoutService**, maka:
* Checkout mengurus **bisnis proses**
* Notification Service mengurus **komunikasi ke user**
* Sistem menjadi **modular, scalable, dan sesuai SOLID**

---
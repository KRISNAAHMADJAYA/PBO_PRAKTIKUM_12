import logging
from abc import ABC, abstractmethod

# KONFIGURASI LOGGING
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)
LOGGER = logging.getLogger("NotificationService")

# ABSTRAKSI
class INotificationSender(ABC):
    """Interface untuk semua pengirim notifikasi."""

    @abstractmethod
    def send(self, user: str, message: str) -> bool:
        """Mengirim notifikasi ke pengguna.

        Args:
            user (str): Nama penerima notifikasi.
            message (str): Isi pesan.

        Returns:
            bool: True jika pengiriman berhasil, False jika gagal.
        """
        pass

# IMPLEMENTASI KONKRIT
class WhatsAppSender(INotificationSender):
    """Pengirim notifikasi melalui WhatsApp."""

    def send(self, user: str, message: str) -> bool:
        LOGGER.info(f"[WA] Mengirim pesan ke {user}: {message}")
        return True

class EmailSender(INotificationSender):
    """Pengirim notifikasi melalui Email."""

    def send(self, user: str, message: str) -> bool:
        LOGGER.info(f"[EMAIL] Mengirim pesan ke {user}: {message}")
        return True

class SmsSender(INotificationSender):
    """Pengirim notifikasi melalui SMS."""

    def send(self, user: str, message: str) -> bool:
        LOGGER.info(f"[SMS] Mengirim pesan ke {user}: {message}")
        return True

class TelegramSender(INotificationSender):
    """Pengirim notifikasi melalui Telegram (bukti OCP)."""

    def send(self, user: str, message: str) -> bool:
        LOGGER.info(f"[TELEGRAM] Mengirim pesan ke {user}: {message}")
        return True

# KELAS KOORDINATOR (SRP & DIP)
class NotificationService:
    """Mengkoordinasi proses pengiriman notifikasi.

    Kelas ini bertanggung jawab mengatur alur pengiriman
    dan bergantung pada abstraksi (Dependency Inversion Principle).
    """

    def __init__(self, sender: INotificationSender):
        """Inisialisasi NotificationService.

        Args:
            sender (INotificationSender): Implementasi pengirim notifikasi.
        """
        self.sender = sender

    def send_notification(self, user: str, message: str) -> bool:
        """Menjalankan proses pengiriman notifikasi.

        Args:
            user (str): Nama penerima.
            message (str): Isi pesan.

        Returns:
            bool: True jika notifikasi berhasil, False jika gagal.
        """
        LOGGER.info("=== Mulai Proses Notifikasi ===")
        success = self.sender.send(user, message)

        if success:
            LOGGER.info("Notifikasi berhasil dikirim.")
            return True

        LOGGER.warning("Notifikasi gagal dikirim.")
        return False

# PROGRAM UTAMA
if __name__ == "__main__":

    LOGGER.info("=== Skenario 1: WhatsApp ===")
    service_wa = NotificationService(WhatsAppSender())
    service_wa.send_notification("Andi", "Pesanan Anda sedang diproses.")

    LOGGER.info("=== Skenario 2: Email ===")
    service_email = NotificationService(EmailSender())
    service_email.send_notification("Budi", "Verifikasi email berhasil.")

    LOGGER.info("=== Skenario 3: SMS ===")
    service_sms = NotificationService(SmsSender())
    service_sms.send_notification("Citra", "Kode OTP Anda: 123456")

    LOGGER.info("=== Skenario 4: Telegram (OCP) ===")
    service_telegram = NotificationService(TelegramSender())
    service_telegram.send_notification("Doni", "Promo spesial 50% untuk Anda!")

import logging
from abc import ABC, abstractmethod
from dataclasses import dataclass

# KONFIGURASI LOGGING (WAJIB ADA DI ATAS)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(name)s - %(message)s'
)
LOGGER = logging.getLogger("CheckoutService")

# MODEL
@dataclass
class Order:
    """Representasi sederhana objek pesanan.

    Attributes:
        customer_name (str): Nama pelanggan.
        total_price (float): Total harga pesanan.
        status (str): Status pesanan, default "open".
    """
    customer_name: str
    total_price: float
    status: str = "open"

# ABSTRAKSI (OCP + DIP)
class IPaymentProcessor(ABC):
    """Interface untuk prosesor pembayaran."""

    @abstractmethod
    def process(self, order: Order) -> bool:
        """Memproses pembayaran.

        Args:
            order (Order): Objek pesanan.

        Returns:
            bool: True jika pembayaran berhasil.
        """
        pass

class INotificationService(ABC):
    """Interface untuk layanan notifikasi."""

    @abstractmethod
    def send(self, order: Order):
        """Mengirim notifikasi.

        Args:
            order (Order): Objek pesanan.
        """
        pass

# IMPLEMENTASI KONKRIT
class CreditCardProcessor(IPaymentProcessor):
    """Implementasi pembayaran menggunakan kartu kredit."""

    def process(self, order: Order) -> bool:
        LOGGER.info("Memproses pembayaran via Credit Card.")
        return True

class EmailNotifier(INotificationService):
    """Layanan notifikasi menggunakan Email."""

    def send(self, order: Order):
        LOGGER.info(f"Mengirim email konfirmasi ke {order.customer_name}.")

# KOORDINATOR (SRP + DIP)
class CheckoutService:
    """Kelas high-level untuk mengkoordinasi proses checkout.

    Memisahkan logika pembayaran dan notifikasi (SRP), serta
    bergantung pada abstraksi, bukan implementasi (DIP).
    """

    def __init__(self, payment_processor: IPaymentProcessor, notifier: INotificationService):
        """Inisialisasi CheckoutService.

        Args:
            payment_processor (IPaymentProcessor): Implementasi pembayaran.
            notifier (INotificationService): Implementasi notifikasi.
        """
        self.payment_processor = payment_processor
        self.notifier = notifier

    def run_checkout(self, order: Order) -> bool:
        """Menjalankan proses checkout.

        Args:
            order (Order): Objek pesanan.

        Returns:
            bool: True jika sukses, False jika gagal.
        """
        LOGGER.info(f"Memulai checkout untuk {order.customer_name}. Total: {order.total_price}")

        payment_success = self.payment_processor.process(order)

        if payment_success:
            order.status = "paid"
            self.notifier.send(order)
            LOGGER.info("Checkout sukses. Status pesanan: PAID.")
            return True
        else:
            LOGGER.error("Checkout gagal. Pembayaran ditolak.")
            return False

# PROGRAM UTAMA (DEMO)
if __name__ == "__main__":

    email_service = EmailNotifier()

    # Skenario 1: Credit Card
    cc_processor = CreditCardProcessor()
    checkout_cc = CheckoutService(payment_processor=cc_processor, notifier=email_service)

    andi_order = Order("Andi", 500000)
    print("\n--- Skenario 1: Credit Card ---")
    checkout_cc.run_checkout(andi_order)

    # Skenario 2: OCP (Tambah metode pembayaran baru: QRIS)
    class QrisProcessor(IPaymentProcessor):
        """Implementasi pembayaran QRIS."""
        def process(self, order: Order) -> bool:
            LOGGER.info("Memproses pembayaran via QRIS.")
            return True

    qris_processor = QrisProcessor()
    checkout_qris = CheckoutService(payment_processor=qris_processor, notifier=email_service)

    budi_order = Order("Budi", 100000)
    print("\n--- Skenario 2: QRIS (OCP) ---")
    checkout_qris.run_checkout(budi_order)

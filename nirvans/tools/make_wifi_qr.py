"""Print the Wi-Fi URL for phones and (re)generate the QR code images.

Used by Show_WiFi_QR.bat:   python tools/make_wifi_qr.py [port]
"""
import os
import socket
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # .../nirvans


def local_ip():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"


def main():
    port = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].isdigit() else os.environ.get("PORT", "5000")
    url = f"http://{local_ip()}:{port}"
    print(f"  Current Wi-Fi LAN IP : {url.split('//')[1].split(':')[0]}")
    print(f"  Mobile Access Link   : {url}")
    try:
        import qrcode
    except ImportError:
        print("  [!] QR not generated: run  python -m pip install qrcode[pil]")
        return
    qr = qrcode.QRCode(box_size=10, border=2)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#0b162c", back_color="white")
    targets = [os.path.join(os.path.dirname(HERE), "WIFI_QR_CODE.png"),
               os.path.join(HERE, "WIFI_QR_CODE.png"),
               os.path.join(HERE, "frontend", "wifi_qr.png")]
    for path in targets:
        try:
            img.save(path)
        except Exception:
            pass
    print("  [OK] Generated fresh QR code: WIFI_QR_CODE.png")


if __name__ == "__main__":
    main()

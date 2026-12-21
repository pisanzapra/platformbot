import serial
import time
import random

# Raspberry Pi üzerindeki Arduino'nun bağlı olduğu seri portu belirtin
arduino_port = "/dev/ttyUSB0"  # Bu port ismini Arduino'nun bağlandığı porta göre güncelleyin

# Arduino ile iletişim için seri portu açın
try:
    ser = serial.Serial(arduino_port, 9600, timeout=5)
    print("Arduino ile bağlantı kuruldu.")
except serial.SerialException as e:
    print("Arduino ile bağlantı kurulamadı. Portu kontrol edin.", e)
    exit(1)

def send_random_command():
    commands = ['F', 'R', 'L', 'M']
    random_command = random.choice(commands)
    ser.write(random_command.encode())
    print(f"Sent command: {random_command}")
    random_sleep_time = random.uniform(1,5)  # 1 ile 5 saniye arasında rastgele bir süre seç
    time.sleep(random_sleep_time)  # İsteğe bağlı, arduino'nun komutu işlemesi için bir süre bekleyebilirsiniz


try:
    print("Program başladı. Rastgele komutlar gönderiliyor. Çıkış için Ctrl+C kullanabilirsiniz.")
    while True:
        send_random_command()

except KeyboardInterrupt:
    print("\nCtrl+C algılandı. Program kapatılıyor.")

finally:
    ser.write(b'P')  # aracı durdur
    ser.close()
    print("Seri port kapatıldı.")


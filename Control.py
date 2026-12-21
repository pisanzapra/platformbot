import serial
import time

# Raspberry Pi üzerindeki Arduino'nun bağlı olduğu seri portu belirtin
arduino_port = "/dev/ttyUSB1"  # Bu port ismini Arduino'nun bağlandığı porta göre güncelleyin

# Arduino ile iletişim için seri portu açın
try:
    ser = serial.Serial(arduino_port, 9600, timeout=5)
    print("Arduino ile bağlantı kuruldu.")
except serial.SerialException as e:
    print("Arduino ile bağlantı kurulamadı. Portu kontrol edin.", e)
    exit(1)

try:
    while True:
        # Kullanıcıdan komut al
        command = input("Enter command (F,B,R,L,M ; P to stop vehicle and Q to quit program): ")

        if command.upper() == 'Q':
            # Eğer 'Q' tuşuna basılırsa programı sonlandır
            break

        # Arduino'ya komut gönder
        ser.write(command.upper().encode())
        time.sleep(0.1)  # İsteğe bağlı olarak gecikme ekleyebilirsiniz

except KeyboardInterrupt:
    print("\nProgram kullanıcı tarafından sonlandırıldı.")

finally:
    ser.write(b'P')  # aracı durdur
    ser.close()
    print("Seri port kapatıldı.")



import requests
import time

URL = "http://18.116.115.81:5000/test"
UMBRAL_LENTO = 1.0

numero = 0

print("Sending requests... (Ctrl+C to stop)\n")

while True:
    numero += 1
    try:
        inicio = time.time()
        r = requests.get(URL, timeout=5)
        tardanza = time.time() - inicio

        if tardanza > UMBRAL_LENTO:
            estado = "⚠ SLOW"
        else:
            estado = "✓ OK"

        print(f"Req #{numero}  {estado}  {tardanza*1000:.0f} ms")

    except requests.exceptions.Timeout:
        print(f"Req #{numero}  X TIMEOUT — Server not responding")
    except:
        print(f"Req #{numero}  X Connection ERROR")

    time.sleep(1)
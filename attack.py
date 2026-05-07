
import threading
import requests
import time

URL = "http://18.116.115.81:5000/test"
TOTAL_SOLICITUDES = 100000
HILOS_SIMULTANEOS = 5000

exitosas = 0
errores = 0

def enviar():
    global exitosas, errores
    try:
        r = requests.get(URL, timeout=5)
        if r.status_code == 200:
            exitosas += 1
        else:
            errores += 1
    except:
        errores += 1

inicio = time.time()

hilos = []
for _ in range(TOTAL_SOLICITUDES):
    t = threading.Thread(target=enviar)
    hilos.append(t)
    t.start()
    # Limit
    while threading.active_count() > HILOS_SIMULTANEOS:
        time.sleep(0.01)

for t in hilos:
    t.join()

duracion = time.time() - inicio
print(f"Tiempo total : {duracion:.2f}s")
print(f"Exitosas     : {exitosas}")
print(f"Errores      : {errores}")
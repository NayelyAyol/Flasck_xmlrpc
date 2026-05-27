import requests
import xmlrpc.client # Ahora sí usamos este cliente para las opciones de consulta

def menu():
    print("\n" + "="*35)
    print("    BANCO HÍBRIDO (FLASK + XML-RPC)   ")
    print("="*35)
    print("[1] Registrar Nueva Cuenta (Flask REST)")
    print("[2] Depositar / Retirar (Flask REST)")
    print("[3] Transferir Dinero (Flask REST)")
    print("[4] Buscar Saldo de Cuenta (XML-RPC)")
    print("[5] Listar Todas las Cuentas (XML-RPC)")
    print("[6] Salir")
    print("="*35)
    return input("Seleccione una opción: ")

def ejecutar():
    # Enlace para la API REST de Flask (Puerto mapeado 4001)
    url_flask = "http://localhost:4010"
    
    # Enlace para el servidor de funciones XML-RPC (Puerto mapeado 4002)
    cliente_xmlrpc = xmlrpc.client.ServerProxy("http://localhost:7000")
    
    while True:
        op = menu()
        
        if op == "1":
            print("\n--- NUEVA CUENTA ---")
            num = input("Número de Cuenta: ")
            titular = input("Nombre del Titular: ")
            monto = float(input("Saldo Inicial ($): "))
            
            res = requests.post(f"{url_flask}/crear_cuenta", json={
                "numero_cuenta": num, "titular": titular, "saldo_inicial": monto
            })
            print(f"\n[Flask]: {res.json().get('mensaje', res.json().get('error'))}")
            
        elif op == "2":
            print("\n--- DEPÓSITO / RETIRO ---")
            num = input("Número de Cuenta: ")
            tipo = input("Acción (deposito/retiro): ").strip().lower()
            monto = float(input("Monto ($): "))
            
            res = requests.post(f"{url_flask}/transaccion", json={
                "tipo": tipo, "cuenta_origen": num, "monto": monto
            })
            print(f"\n[Flask]: {res.json().get('mensaje', res.json().get('error'))}")
            
        elif op == "3":
            print("\n--- TRANSFERENCIA ---")
            origen = input("Cuenta de Origen: ")
            destino = input("Cuenta de Destino: ")
            monto = float(input("Monto ($): "))
            
            res = requests.post(f"{url_flask}/transaccion", json={
                "tipo": "transferencia", "cuenta_origen": origen, "cuenta_destino": destino, "monto": monto
            })
            print(f"\n[Flask]: {res.json().get('mensaje', res.json().get('error'))}")
            
        elif op == "4":
            print("\n--- CONSULTAR CUENTA VÍA XML-RPC ---")
            num = input("Ingrese número de cuenta: ")
            
            # Llamamos a la función remota del servidor XML-RPC
            respuesta = cliente_xmlrpc.buscar_cuenta(num)
            
            if respuesta["status"] == "ok":
                print(f"\n[XML-RPC]: Cuenta: {respuesta['numero']} | Titular: {respuesta['titular']} | Saldo: ${respuesta['saldo']}")
            else:
                print(f"\n[XML-RPC]: Error -> {respuesta['mensaje']}")
                
        elif op == "5":
            print("\n--- CATÁLOGO GLOBAL VÍA XML-RPC ---")
            respuesta = cliente_xmlrpc.listar_cuentas()
            
            if respuesta["status"] == "ok":
                for num, datos in respuesta["datos"].items():
                    print(f"Cuenta: {num} | Dueño: {datos['titular']} | Saldo: ${datos['saldo']}")
            else:
                print(f"\n[XML-RPC]: Error -> {respuesta['mensaje']}")
                
        elif op == "6":
            print("\n¡Banca cerrada! Hasta luego, corazón.")
            break

if __name__ == "__main__":
    ejecutar()
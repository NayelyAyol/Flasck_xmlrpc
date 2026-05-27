from xmlrpc.server import SimpleXMLRPCServer
import requests # Necesario para conectarse a la API de Flask por HTTP interno

def buscar_cuenta_rpc(numero_cuenta):
    """Función remota que el cliente llamará para buscar un saldo"""
    print(f"[XML-RPC] Solicitud de búsqueda para la cuenta: {numero_cuenta}")
    
    try:
        # Hacemos una petición GET al contenedor de Flask usando su nombre en la red
        respuesta = requests.get(f"http://flask_xml:5000/api/obtener_cuenta/{numero_cuenta}")
        
        if respuesta.status_code == 200:
            datos = respuesta.json()
            # Retornamos los datos limpios en un diccionario
            return {
                "status": "ok",
                "numero": datos["numero_cuenta"],
                "titular": datos["titular"],
                "saldo": datos["saldo"]
            }
    except Exception as e:
        return {"status": "error", "mensaje": f"Fallo de conexión interna: {str(e)}"}
        
    return {"status": "error", "mensaje": "Cuenta no encontrada en la base de datos."}

def listar_cuentas_rpc():
    """Función remota que devuelve todo el catálogo consolidado desde Flask"""
    print("[XML-RPC] Extrayendo catálogo global de cuentas desde Flask...")
    
    try:
        respuesta = requests.get("http://flask_xml:5000/api/listar_todo")
        if respuesta.status_code == 200:
            # Retornamos directamente el diccionario de Flask (XML-RPC sabe serializar dicts nativos)
            return {"status": "ok", "datos": respuesta.json()}
    except Exception as e:
        return {"status": "error", "mensaje": f"Fallo de conexión interna: {str(e)}"}

# Levantamos el servidor XML-RPC en la IP de Docker y en el puerto interno 9000
servidor = SimpleXMLRPCServer(("0.0.0.0", 9000))

# Registramos nuestras funciones para que el cliente externo las pueda usar
servidor.register_function(buscar_cuenta_rpc, "buscar_cuenta")
servidor.register_function(listar_cuentas_rpc, "listar_cuentas")

print("Servidor XML-RPC de consultas activo en el puerto 9000...")
servidor.serve_forever()
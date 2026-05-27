from flask import Flask, request, jsonify
import os

app = Flask(__name__) # Inicializamos Flask

# Almacén central único de cuentas bancarias
cuentas_bancarias = {
    "111222": {"titular": "Maria Jose", "saldo": 500.0},
    "333444": {"titular": "Carlos Andres", "saldo": 1200.50}
}

@app.route("/crear_cuenta", methods=["POST"])
def crear_cuenta():
    """Ruta para registrar una cuenta nueva"""
    data = request.json
    num = data.get("numero_cuenta")
    titular = data.get("titular")
    saldo_ini = float(data.get("saldo_inicial", 0.0))
    
    if num in cuentas_bancarias:
        return jsonify({"error": "La cuenta ya existe"}), 400
        
    cuentas_bancarias[num] = {"titular": titular, "saldo": saldo_ini}
    return jsonify({"mensaje": f"Cuenta de {titular} creada con éxito."}), 201

@app.route("/transaccion", methods=["POST"])
def transaccion():
    """Ruta para Depósitos, Retiros y Transferencias"""
    data = request.json
    tipo = data.get("tipo")
    cuenta_origen = data.get("cuenta_origen")
    monto = float(data.get("monto", 0.0))
    
    if cuenta_origen not in cuentas_bancarias:
        return jsonify({"error": "Cuenta origen no encontrada"}), 404
        
    if tipo == "deposito":
        cuentas_bancarias[cuenta_origen]["saldo"] += monto
        return jsonify({"mensaje": f"Depósito ok. Saldo actual: ${cuentas_bancarias[cuenta_origen]['saldo']}"})
        
    elif tipo == "retiro":
        if cuentas_bancarias[cuenta_origen]["saldo"] < monto:
            return jsonify({"error": "Fondos insuficientes"}), 400
        cuentas_bancarias[cuenta_origen]["saldo"] -= monto
        return jsonify({"mensaje": f"Retiro ok. Saldo actual: ${cuentas_bancarias[cuenta_origen]['saldo']}"})
        
    elif tipo == "transferencia":
        cuenta_destino = data.get("cuenta_destino")
        if cuenta_destino not in cuentas_bancarias:
            return jsonify({"error": "Cuenta destino no encontrada"}), 404
        if cuentas_bancarias[cuenta_origen]["saldo"] < monto:
            return jsonify({"error": "Fondos insuficientes para transferir"}), 400
            
        cuentas_bancarias[cuenta_origen]["saldo"] -= monto
        cuentas_bancarias[cuenta_destino]["saldo"] += monto
        
        # Guardamos registro en el volumen compartido
        os.makedirs("/app/historico", exist_ok=True)
        with open("/app/historico/transferencias.txt", "a") as f:
            f.write(f"De: {cuenta_origen} a {cuenta_destino} | Monto: ${monto}\n")
            
        return jsonify({"mensaje": "Transferencia realizada con éxito."})

# --- ENLACES EXCLUSIVOS PARA QUE EL SERVIDOR XML-RPC CONSULTE ---

@app.route("/api/obtener_cuenta/<numero>", methods=["GET"])
def obtener_cuenta(numero):
    """Permite a XML-RPC buscar los datos de una cuenta"""
    if numero in cuentas_bancarias:
        return jsonify({
            "encontrado": True,
            "numero_cuenta": numero,
            "titular": cuentas_bancarias[numero]["titular"],
            "saldo": cuentas_bancarias[numero]["saldo"]
        })
    return jsonify({"encontrado": False}), 404

@app.route("/api/listar_todo", methods=["GET"])
def listar_todo():
    """Permite a XML-RPC jalarse todo el diccionario de saldos"""
    return jsonify(cuentas_bancarias)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
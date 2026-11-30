from flask import Flask, render_template, request

app = Flask(__name__)

PRECIO_TARRO = 9000

USUARIOS = {
    "juan": {"contrasena": "admin", "rol": "Administrador"},
    "pepe": {"contrasena": "user", "rol": "Usuario"},
}


def calcular_compra(edad: int, cantidad: int) -> tuple[float, float, float]:
    total_sin_descuento = float(cantidad * PRECIO_TARRO)

    if 18 <= edad <= 30:
        porcentaje_descuento = 0.15
    elif edad > 30:
        porcentaje_descuento = 0.25
    else:
        porcentaje_descuento = 0.0

    descuento = total_sin_descuento * porcentaje_descuento
    total_a_pagar = total_sin_descuento - descuento
    return total_sin_descuento, descuento, total_a_pagar


def verificar_credenciales(nombre: str, contrasena: str) -> str:
    usuario = USUARIOS.get(nombre)
    if usuario and usuario["contrasena"] == contrasena:
        return f"Bienvenido {usuario['rol']} {nombre}"
    return "Usuario o contraseña incorrectos"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad = int(request.form.get("edad", 0))
        cantidad = int(request.form.get("cantidad", 0))

        total_sin_descuento, descuento, total_a_pagar = calcular_compra(edad, cantidad)
        resultado = {
            "nombre": nombre,
            "total_sin_descuento": total_sin_descuento,
            "descuento": descuento,
            "total_a_pagar": total_a_pagar,
        }

    return render_template("ejercicio1.html", resultado=resultado)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        contrasena = request.form.get("contrasena", "")
        mensaje = verificar_credenciales(nombre, contrasena)

    return render_template("ejercicio2.html", mensaje=mensaje)


if __name__ == "__main__":
    app.run(debug=True)
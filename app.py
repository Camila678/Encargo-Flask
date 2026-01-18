from flask import Flask, render_template, request

app = Flask(__name__)

# --------------------
# MENÚ PRINCIPAL
# --------------------
@app.route("/")
def index():
    return render_template("index.html")


# --------------------
# EJERCICIO 1
# Promedio + Asistencia
# --------------------
@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "POST":
        n1 = int(request.form["nota1"])
        n2 = int(request.form["nota2"])
        n3 = int(request.form["nota3"])
        asistencia = int(request.form["asistencia"])

        promedio = (n1 + n2 + n3) / 3

        if promedio >= 40 and asistencia >= 75:
            estado = "APROBADO"
        else:
            estado = "REPROBADO"

        return render_template(
            "resultado1.html",
            promedio=round(promedio, 2),
            asistencia=asistencia,
            estado=estado
        )

    return render_template("ejercicio1.html")


# --------------------
# EJERCICIO 2
# Nombre con más caracteres
# --------------------
@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    if request.method == "POST":
        nombre1 = request.form["nombre1"].strip()
        nombre2 = request.form["nombre2"].strip()
        nombre3 = request.form["nombre3"].strip()

        mayor = max([nombre1, nombre2, nombre3], key=len)

        return render_template(
            "resultado2.html",
            mayor=mayor,
            cantidad=len(mayor)
        )

    return render_template("ejercicio2.html")


# --------------------
# EJECUCIÓN
# --------------------
if __name__ == "__main__":
    app.run(debug=True)


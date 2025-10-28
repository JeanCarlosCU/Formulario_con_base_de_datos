from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

app = Flask(__name__)
app.secret_key = "clave_secreta_de_jean"


def crear_tabla():
    conexion = sqlite3.connect("usuarios.db")
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            contraseña TEXT NOT NULL
        )
    """)
    conexion.commit()
    conexion.close()

crear_tabla()


@app.route('/')
def inicio():
    usuario = session.get("usuario")
    return render_template('inicio.html', creador="Ceniceros Uribe Jean Carlos", usuario=usuario)

@app.route('/animales')
def animales():
    return render_template('Animales_E.html', creador="Ceniceros Uribe Jean Carlos")

@app.route('/vehiculos')
def vehiculos():
    return render_template('Vehiculos_A.html', creador="Ceniceros Uribe Jean Carlos")

@app.route('/maravillas')
def maravillas():
    return render_template('LMM.html', creador="Ceniceros Uribe Jean Carlos")

@app.route('/gustos')
def gustos():
    return render_template('LoQueMeGusta.html', creador="Ceniceros Uribe Jean Carlos")


@app.route('/crear_cuenta', methods=["GET", "POST"])
def crear_cuenta():
    if request.method == "POST":
        nombre = request.form["nombre"]
        email = request.form["email"]
        contraseña = request.form["contraseña"]

        conexion = sqlite3.connect("usuarios.db")
        cursor = conexion.cursor()
        try:
            cursor.execute("INSERT INTO usuarios (nombre, email, contraseña) VALUES (?, ?, ?)",
                           (nombre, email, contraseña))
            conexion.commit()
            conexion.close()
            return redirect(url_for("iniciar_sesion"))
        except sqlite3.IntegrityError:
            conexion.close()
            return "Ese correo ya está registrado."
    return render_template('crear_cuenta.html', creador="Ceniceros Uribe Jean Carlos")



@app.route('/iniciar_sesion', methods=["GET", "POST"])
def iniciar_sesion():
    if request.method == "POST":
        email = request.form["email"]
        contraseña = request.form["contraseña"]

        conexion = sqlite3.connect("usuarios.db")
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE email = ? AND contraseña = ?", (email, contraseña))
        usuario = cursor.fetchone()
        conexion.close()

        if usuario:
            session["usuario"] = usuario[1]  # guarda el nombre
            return redirect(url_for("inicio"))
        else:
            return "Correo o contraseña incorrectos."

    return render_template('inicio_de_sesion.html', creador="Ceniceros Uribe Jean Carlos")



@app.route('/cerrar_sesion')
def cerrar_sesion():
    session.pop("usuario", None)
    return redirect(url_for("inicio"))



if __name__ == "__main__":
    app.run(debug=True)

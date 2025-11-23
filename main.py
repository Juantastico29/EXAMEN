from flask import Flask, render_template, request

app = Flask(__name__)

# ---------------- FUNCIONES PARA ARCHIVO ----------------

def cargar_usuarios():
    usuarios = {}
    try:
        with open("usuarios.txt", "r") as file:
            for linea in file:
                usuario, contraseña, mensaje = linea.strip().split(",")
                usuarios[usuario] = (contraseña, mensaje)
    except FileNotFoundError:
        pass
    return usuarios


def guardar_usuario_archivo(usuario, contraseña, mensaje):
    with open("usuarios.txt", "a") as file:
        file.write(f"{usuario},{contraseña},{mensaje}\n")


# ---------------- CARGAR USUARIOS AL INICIAR ----------------

usuarios = cargar_usuarios()


@app.route('/')
def index():
    return render_template('index.html')


# ---------------- EJERCICIO 1 ----------------

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None

    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        tarros = int(request.form['tarros'])

        precio = 9000
        total_sin_desc = tarros * precio

        if 18 <= edad <= 30:
            descuento = total_sin_desc * 0.15
        elif edad > 30:
            descuento = total_sin_desc * 0.25
        else:
            descuento = 0

        total_final = total_sin_desc - descuento

        resultado = {
            "nombre": nombre,
            "edad": edad,
            "tarros": tarros,
            "total_sin_desc": total_sin_desc,
            "descuento": descuento,
            "total_final": total_final
        }

    return render_template('ejercicio1.html', resultado=resultado)


# ---------------- EJERCICIO 2 (LOGIN) ----------------

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = None

    if request.method == 'POST':
        usuario = request.form['usuario']
        password = request.form['password']

        # Validación contra archivo
        if usuario in usuarios and password == usuarios[usuario][0]:
            mensaje = usuarios[usuario][1]
        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template('ejercicio2.html', mensaje=mensaje)


# ---------------- REGISTRAR USUARIO NUEVO ----------------

@app.route('/registrar', methods=['GET'])
def registrar():
    return render_template('registrar.html')


@app.route('/guardar_usuario', methods=['POST'])
def guardar_usuario():
    nuevo_usuario = request.form['usuario']
    nueva_pass = request.form['password']

    if nuevo_usuario in usuarios:
        mensaje = "El usuario ya existe."
    else:
        texto_bienvenida = f"Bienvenido usuario {nuevo_usuario}"

        usuarios[nuevo_usuario] = (nueva_pass, texto_bienvenida)

        guardar_usuario_archivo(nuevo_usuario, nueva_pass, texto_bienvenida)

        mensaje = "Usuario registrado correctamente."

    return render_template('ejercicio2.html', mensaje=mensaje)


if __name__ == '__main__':
    app.run(debug=True)

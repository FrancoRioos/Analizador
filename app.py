
from flask import Flask, render_template, request

app = Flask(__name__)

# Contraseñas comunes y fáciles de adivinar
contraseñas_comunes = [
    "123456",
    "123456789",
    "password",
    "qwerty",
    "admin",
    "admin123",
    "12345678",
    "abc123",
    "111111",
    "123123",
    "password123",
    "654321"
]

# Secuencias predecibles
secuencias_comunes = [
    "123456",
    "654321",
    "abcdef",
    "qwerty",
    "asdfgh",
    "zxcvbn",
    "987654",
    "123123"
]


@app.route("/", methods=["GET", "POST"])
def inicio():

    resultado = None

    if request.method == "POST":

        contraseña = request.form.get("contraseña", "")
        
        # Comprobar si es una contraseña común
        contraseña_comun = contraseña.lower() in contraseñas_comunes
        
        # Comprobar si tiene caracteres repetidos consecutivamente
        caracteres_repetidos = any(
        contraseña[i] == contraseña[i + 1] == contraseña[i + 2]
        for i in range(len(contraseña) - 2)
        )
        
        # Comprobar si contiene secuencias predecibles
        secuencia_predecible = any(
        secuencia in contraseña.lower()
        for secuencia in secuencias_comunes
        )
        
        # Comprobar patrones numéricos repetidos
        patron_numerico = any(
        contraseña[i:i + 4].isdigit()
        and contraseña[i:i + 4] in ["2026", "2025", "2024", "2000", "1999"]
        for i in range(len(contraseña) - 3)
        )

        puntuacion = 0

        # Comprobar longitud
        longitud = len(contraseña) >= 8

        # Comprobar mayúsculas
        mayusculas = any(letra.isupper() for letra in contraseña)

        # Comprobar minúsculas
        minusculas = any(letra.islower() for letra in contraseña)

        # Comprobar números
        numeros = any(caracter.isdigit() for caracter in contraseña)

        # Comprobar caracteres especiales
        especiales = any(
            not caracter.isalnum() and not caracter.isspace()
            for caracter in contraseña
        )

        # Calcular puntuación
        if longitud:
            puntuacion += 1

        if mayusculas:
            puntuacion += 1

        if minusculas:
            puntuacion += 1

        if numeros:
            puntuacion += 1

        if especiales:
            puntuacion += 1

        # Penalizar contraseñas débiles
        if contraseña_comun:
            puntuacion -= 2

        if caracteres_repetidos:
            puntuacion -= 1

        if secuencia_predecible:
            puntuacion -= 1

        if patron_numerico:
            puntuacion -= 1

        # Evitar puntuaciones negativas
        puntuacion = max(0, puntuacion)

        # Calcular porcentaje
        porcentaje = puntuacion * 20

        # Clasificar seguridad
        if puntuacion <= 2:
            nivel = "baja"

        elif puntuacion <= 4:
            nivel = "media"

        else:
            nivel = "alta"

        # Guardar resultados
        resultado = {
            "longitud": longitud,
            "mayusculas": mayusculas,
            "minusculas": minusculas,
            "numeros": numeros,
            "especiales": especiales,
            "nivel": nivel,
            "puntuacion": puntuacion,
            "porcentaje": porcentaje,
            "contraseña_comun": contraseña_comun,
            "caracteres_repetidos": caracteres_repetidos,
            "secuencia_predecible": secuencia_predecible,
            "patron_numerico": patron_numerico,
        }

    return render_template("index.html", resultado=resultado)


if __name__ == "__main__":
    app.run(debug=True)

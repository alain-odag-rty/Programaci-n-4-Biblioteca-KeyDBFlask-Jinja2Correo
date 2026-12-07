
import os

from dotenv import load_dotenv
from flask import Flask
from flask_mail import Mail, Message

# Cargar variables de entorno
load_dotenv()

app = Flask(__name__)

# Configuración SMTP
app.config["MAIL_SERVER"] = os.getenv("MAIL_SERVER")
app.config["MAIL_PORT"] = int(os.getenv("MAIL_PORT", 587))
app.config["MAIL_USERNAME"] = os.getenv("MAIL_USERNAME")
app.config["MAIL_PASSWORD"] = os.getenv("MAIL_PASSWORD")

app.config["MAIL_USE_TLS"] = True
app.config["MAIL_USE_SSL"] = False

app.config["MAIL_DEFAULT_SENDER"] = os.getenv("MAIL_USERNAME")

mail = Mail(app)

# Obtener destinatario
destinatario = os.getenv("MAIL_RECIPIENT")

try:

    with app.app_context():

        mensaje = Message(
            subject="Prueba SMTP - Biblioteca Personal",
            recipients=[destinatario],
            body="""
Hola.

Este es un correo de prueba de nuestra aplicación
de biblioteca personal.

La conexión SMTP funciona correctamente.

Saludos.
"""
        )

        mail.send(mensaje)

        print("Correo enviado correctamente.")
        print("Destinatario:", destinatario)

except Exception as e:

    print("Error al enviar el correo:")
    print(type(e).__name__, str(e))

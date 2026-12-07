from celery_app import celery
from flask_mail import Message

@celery.task(
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={"max_retries": 3}
)
def enviar_correo(destinatario, asunto, mensaje):
    from importlib import import_module

    modulo = import_module(
        "Programaci-n-4-Biblioteca-KeyDBFlask-Jinja2Correo"
    )

    app = modulo.app
    mail = modulo.mail

    with app.app_context():
        correo = Message(
            subject=asunto,
            recipients=[destinatario],
            body=mensaje,
            sender=app.config["MAIL_DEFAULT_SENDER"]
        )

        mail.send(correo)

        print("Correo enviado correctamente a:", destinatario)
        return True
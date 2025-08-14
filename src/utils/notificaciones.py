# Envío de notificaciones por email
import smtplib
from email.mime.text import MIMEText

def enviar_email(destinatario, asunto, mensaje, remitente, password):
    msg = MIMEText(mensaje)
    msg['Subject'] = asunto
    msg['From'] = remitente
    msg['To'] = destinatario
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(remitente, password)
        server.sendmail(remitente, [destinatario], msg.as_string())

# FUNCIONES PARA AUTOMATIZAR NOTIFICACIONES SEGÚN ESTADO DE PEDIDO
# def notificar_estado_pedido(destinatario, estado, pedido_id, remitente, password):
#     asunto = f"Actualización de pedido #{pedido_id}"
#     mensaje = f"Su pedido ha cambiado al estado: {estado}."
#     enviar_email(destinatario, asunto, mensaje, remitente, password)
#
# SUGERENCIA: Integrar esta función en el backend y la interfaz gráfica para disparar notificaciones automáticas al cambiar el estado del pedido.
# Para SMS, se recomienda integrar una API externa como Twilio.

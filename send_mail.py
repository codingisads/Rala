import smtplib, ssl
from email.mime.text import MIMEText

port = 465  # SSL

# crea una conexión segura
context = ssl.create_default_context()

def send_subject_email(remitente: str, contraseña: str, destinatario: str, subject: str):
    try:
        msg = MIMEText('', 'plain', 'utf-8') #dejamos el body vacío en esta ocasión
        msg['Subject'] = subject
        msg['From'] = remitente
        msg['To'] = destinatario

        with smtplib.SMTP_SSL('smtp.gmail.com', port, context= context) as server:
            server.login(remitente, contraseña)        
            server.sendmail(remitente, destinatario, msg.as_string())
            
        print(f"Correo enviado a: {destinatario}, revisa tu bandeja de entrada.")
    except Exception as e:
        print(f'Error enviando correo: {e}')
        return
    
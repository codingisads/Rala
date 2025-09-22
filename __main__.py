from fetch_json import get_json
from send_mail import send_subject_email
import os
import dotenv

dotenv.load_dotenv()

URL = os.getenv("URL")
REMITENTE = os.getenv("GMAIL_USER")
PASSWORD = os.getenv("GMAIL_PASS")
DESTINATARIO = os.getenv("GMAIL_DEST")

JSON_FIELD = 'title'

def main() -> int:
    # obtener json
    data = get_json(URL)
    
    if data is None:
        print("No se pudo obtener el JSON")
        exit(1)
    
    title = data.get(JSON_FIELD, None)
    if title is None:
        print(f'No se encontró el campo "{JSON_FIELD}" en el JSON')
        exit(1)
    
    # enviar el email
    send_subject_email(REMITENTE, PASSWORD, DESTINATARIO, title)

if __name__ == "__main__":
    raise SystemExit(main())
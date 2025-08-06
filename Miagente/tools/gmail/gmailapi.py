import os.path
from datetime import datetime, timedelta
import base64
from email.mime.text import MIMEText
from googleapiclient.discovery import build
from gmail.auth.googleauth import get_credentials

def get_service():
    creds = get_credentials()
    return build("gmail", "v1", credentials=creds)

def get_last_emails(n=5):
    service = get_service()
    results = service.users().messages().list(userId='me', maxResults=n).execute()
    messages = results.get('messages', [])
    emails = []
    for msg in messages:
        msg_data = service.users().messages().get(userId='me', id=msg['id']).execute()
        headers = msg_data['payload'].get('headers', [])
        subject = next((h['value'] for h in headers if h['name'] == 'Subject'), '(Sin asunto)')
        from_ = next((h['value'] for h in headers if h['name'] == 'From'), '(Desconocido)')
        snippet = msg_data.get('snippet', '')
        emails.append({
            'from': from_,
            'subject': subject,
            'snippet': snippet
        })
    return emails

def send_email(to: str, subject: str, body: str):
    service = get_service()
    message = MIMEText(body)
    message['to'] = to
    message['subject'] = subject
    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
    message_body = {'raw': raw}
    sent = service.users().messages().send(userId='me', body=message_body).execute()
    return {"status": "sent", "id": sent["id"]}

def get_emails_by_date(date_str: str, unread: bool = False, max_results: int = 10):
   
    service = get_service()

    # Convertir fecha a timestamps
    date_obj = datetime.strptime(date_str, "%Y-%m-%d")
    after = int(date_obj.timestamp())
    before = int((date_obj + timedelta(days=1)).timestamp())

    # Armar query
    query = f"after:{after} before:{before}"
    if unread:
        query += " is:unread"

    results = service.users().messages().list(userId='me', q=query, maxResults=max_results).execute()
    messages = results.get('messages', [])
    emails = []

    for msg in messages:
        msg_data = service.users().messages().get(userId='me', id=msg['id']).execute()
        headers = msg_data['payload'].get('headers', [])
        subject = next((h['value'] for h in headers if h['name'] == 'Subject'), '(Sin asunto)')
        from_ = next((h['value'] for h in headers if h['name'] == 'From'), '(Desconocido)')
        snippet = msg_data.get('snippet', '')
        emails.append({
            'from': from_,
            'subject': subject,
            'snippet': snippet
        })

    return emails
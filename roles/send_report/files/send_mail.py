"""Sends one HTML mail. The message and the login are a JSON object on the standard input, so that neither is on a command line.

The connection is encrypted from its first byte, and the certificate of the server must be valid for its name: without that check a
machine in between could answer in its place and read the password.
"""
import email.message
import email.utils
import json
import smtplib
import ssl
import sys

mail = json.load(sys.stdin)
message = email.message.EmailMessage()
message["Subject"] = " ".join(mail["subject"].split())
message["From"] = mail["user"]
message["To"] = mail["to"]
message["Date"] = email.utils.formatdate(localtime=True)
message["Message-ID"] = email.utils.make_msgid(domain=mail["user"].rpartition("@")[2])
message.set_content(mail["body"], subtype="html")
try:
    with smtplib.SMTP_SSL(mail["host"], int(mail["port"]), timeout=30, context=ssl.create_default_context()) as server:
        server.login(mail["user"], mail["password"])
        server.send_message(message)
except (smtplib.SMTPException, OSError) as error:
    sys.exit("%s:%s: %s" % (mail["host"], mail["port"], error))

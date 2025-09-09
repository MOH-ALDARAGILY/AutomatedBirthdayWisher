from email.mime.multipart import MIMEMultipart


class CustomMessage:
    def __init__(self):
        super().__init__()
        self._message = MIMEMultipart()

    @property
    def subject(self):
        return self._message["Subject"]

    @subject.setter
    def subject(self, value):
        self._message["Subject"] = value

    @property
    def sender(self):
        return self._message["From"]

    @sender.setter
    def sender(self, value):
        self._message["From"] = value

    @property
    def recipient(self):
        return self._message["To"]

    @recipient.setter
    def recipient(self, value):
        self._message["To"] = value

    def attach_body(self, body):
        self._message.attach(body)

    def attach_files(self, attachments):
        for attachment in attachments:
            self._message.attach(attachment)

    @property
    def message(self):
        return self._message

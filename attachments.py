from email import encoders
from email.mime.base import MIMEBase


class Attachments:
    def __init__(self, directory):
        self._attachments = []
        if directory.is_dir():
            try:
                for file_path in directory.iterdir():
                    if file_path.is_file():
                        with open(file_path, "rb") as file:
                            part = MIMEBase("application", "octet-stream")
                            part.set_payload(file.read())
                        encoders.encode_base64(part)
                        part.add_header(
                            "Content-Disposition",
                            f"attachment; filename = {file_path.name}",
                        )
                        self._attachments.append(part)
            except Exception as error:
                print(f"An unexpected error occurred: {error}")

    @property
    def attachments(self):
        return self._attachments

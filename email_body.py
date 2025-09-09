from email.mime.text import MIMEText


class EmailBody:
    def __init__(self, quote, letter, sender, recipient):
        super().__init__()
        self._quote = quote
        self._letter = letter
        self._body = self._letter
        self._sender = sender
        self._recipient = recipient

    @property
    def body(self):
        self._body = self._body.replace(
            "[NAME]",
            f"{self._recipient["last_name"].upper()} {self._recipient["first_name"].title()}",
        )
        self._body = self._body.replace("[QUOTE]", self._quote)
        self._body = self._body.replace("[SENDER]", self._sender)
        return MIMEText(self._body, "plain")

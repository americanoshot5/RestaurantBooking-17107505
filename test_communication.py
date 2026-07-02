from communication import SmsSender, MailSender

class TestableSmsSender(SmsSender):
    def __init__(self):
        super().__init__()
        self._send_called = False

    def send(self, schedule):
        print("테스트용 sms send 실행")
        self._send_called = True

    @property
    def send_called(self):
        return self._send_called


class TestableMailSender(MailSender):
    def __init__(self):
        self._send_mail_count = 0

    def send_email(self, schedule):
        print("테스트용 email send 실행")
        self._send_mail_count += 1

    @property
    def send_mail_count(self):
        return self._send_mail_count
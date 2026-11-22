class NotificationService:
    def send(self, user_contact: str, message: str, channel: str):
        if channel == "email":
            print(f"Отправка Email на {user_contact}: {message}")
        elif channel == "sms":
            print(f"Отправка SMS на {user_contact}: {message}")
        else:
            raise ValueError("Неизвестный канал")

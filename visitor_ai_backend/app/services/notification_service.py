class NotificationService:
    def __init__(self, provider: str = "console"):
        self.provider = provider

    def send_notification(self, payload: dict):
        # placeholder: push to email/slack/webhook
        print("Notification sent:", payload)

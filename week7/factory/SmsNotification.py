from NotificationAbstract import NotificationAbstract

class SmsNotification(NotificationAbstract):

    def __init__(self,content:str):
        self.content=content

    def sendMessage(self):
        print(f"Sending Message {self.content} via Sms!!")


from NotificationAbstract import NotificationAbstract

class MailNotification(NotificationAbstract):

    def __init__(self,content:str):
        self.content=content

    def sendMessage(self):
        print(f"Sending Message {self.content} via Mail!!")


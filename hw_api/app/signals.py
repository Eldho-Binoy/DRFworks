from django.db.models.signals import  post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from django.core.mail import send_mail

@receiver(post_save, sender=User)
def welcome_email(sender, instance, created, **kwargs):
    if created:
        send_mail(
            subject='Welcome to our app',
            message='Thank you for registering with us!',
            from_email=None,
            recipient_list=[instance.email],
            fail_silently=False
        )

        # # Download the helper library from https://www.twilio.com/docs/python/install
        # import os
        # from twilio.rest import Client
        #
        # # Find your Account SID and Auth Token at twilio.com/console
        # # and set the environment variables. See http://twil.io/secure
        # # account_sid = os.environ["TWILIO_ACCOUNT_SID"]
        # # auth_token = os.environ["TWILIO_AUTH_TOKEN"]
        #
        # account_sid = "AC8cc166d5aab2e111873397784de66ef0"
        # auth_token = "03a3b398e342dc7f1b83efc52364145d"
        #
        # client = Client(account_sid, auth_token)
        #
        #
        # message = client.messages.create(
        #     to="+919048747780",
        #     from_="+17372212163",
        #     body="sms_appointment_reminders",
        # )
        #
        # print(message.sid)
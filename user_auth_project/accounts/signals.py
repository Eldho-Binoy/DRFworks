from django.db.models.signals import  post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from django.core.mail import send_mail

# AC8cc166d5aab2e111873397784de66ef0
# 03a3b398e342dc7f1b83efc52364145d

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


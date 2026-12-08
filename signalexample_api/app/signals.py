from django.dispatch import receiver
from django.db.models.signals import post_save
from datetime import timedelta
from app.models import BookIssue
from datetime import datetime

@receiver(post_save,sender=BookIssue)
def handle_bookIsuue(sender,instance,created,**kwargs):

    #Sender - BookIssue
    #insatnce=BookIssue Record -->book,student_name,issue_date,status
    #created-True after creation
    if created:
        #due_date
        instance.due_date=instance.issued_date+timedelta(days=14)
        instance.save(update_fields=['due_date'])

        #(book available copies)-1
        book=instance.book
        book.available_copies-=1
        book.save(update_fields=['available_copies'])

    else:
        if instance.status=="returned" and not(instance.return_date):
            instance.return_date=datetime.now()
            instance.save(update_fields=['return_date'])

            book = instance.book
            book.available_copies += 1
            book.save(update_fields=['available_copies'])
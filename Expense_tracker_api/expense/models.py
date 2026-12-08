from django.db import models

# Create your models here.
class expense(models.Model):
    category_choices=(('food','Food'),
                      ('bill','Bill'),
                      ('shopping','Shopping'),
                      ('travel','Travel'),
                      ('health','Health'),
                      ('others','Others'))
    payment_choices=(('upi','Upi'),('cash','Cash'))
    priority_choices=(('want','Want'),('need','Need'))
    title=models.CharField(max_length=20)
    amount=models.IntegerField()
    category=models.CharField(max_length=20,choices=category_choices)
    priority=models.CharField(max_length=20,choices=priority_choices)
    payment_method=models.CharField(max_length=20,choices=payment_choices)
    created=models.DateTimeField(auto_now_add=True)
    updated=models.DateTimeField(auto_now=True)
    user=models.ForeignKey(User,on_delete=models.CASCADE)
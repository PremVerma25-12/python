from django.db import models

class Phone(models.Model):
     name = models.CharField(max_length=100)
     price = models.IntegerField()
     is_second_hand = models.BooleanField(default=False)

     def __str__(self):
         return self.name
   
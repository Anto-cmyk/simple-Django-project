from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    location = models.CharField(max_length=100,default='default')
    owner = models.CharField(max_length=200,default='default')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

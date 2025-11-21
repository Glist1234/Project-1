from django.db import models

class Customers(models.Model):
    surname = models.CharField(max_length=60)
    phone = models.CharField(max_length=12)
    adress = models.CharField(max_length=240)

class Orders(models.Model):
    customer = models.ForeignKey(Customers, on_delete=models.CASCADE)
    order_date = models.DateTimeField(auto_now_add=True)

class Ordered_products(models.Model):
    order = models.ForeignKey(Orders, on_delete=models.CASCADE)
    title = models.CharField(max_length=120)
    quantitle = models.IntegerField()
    price = models.FloatField()



from django.db import models

class Book(models.Model):
    code = models.CharField(max_length=10, unique=True)
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f'{self.title}'

class Order(models.Model):
    order_number = models.CharField(max_length=10, unique=True)
    date_ordered = models.DateTimeField(auto_now_add=True)
    customer_lastname = models.CharField(max_length=100)

    def __str__(self):
        return f'Заказ #{self.order_number}'

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    book_code = models.ForeignKey(Book, to_field='code', on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f'{self.book_code}, кол-во: {self.quantity}'
from django.db import models
from decimal import Decimal
from django.core.validators import MaxValueValidator, MinValueValidator

class Item(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название товара")
    description = models.TextField(verbose_name="Описание товара")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена товара")

    currency = models.CharField(max_length=3, choices=[("rub", "RUB"), ("usd", "USD"),], default="rub", verbose_name="Валюта")

    def __str__(self):
        return self.name

class Order(models.Model):
    items = models.ManyToManyField(Item, related_name="orders", through='OrderItem')
    def __str__(self):
        return str(self.id)

    def get_total_price(self):
        total_price = Decimal("0.00")

        for orderitem in self.positions.all():
            total_price += orderitem.item.price * orderitem.quantity

        discount = getattr(self, "discount", None)

        if discount and discount.value > 0:
            total_price -= total_price * discount.value / 100

        tax = getattr(self, "tax", None)
        
        if tax and tax.value > 0:
            total_price += total_price * tax.value / 100

        return total_price
    def get_items(self):
        return list(self.items.all())

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="positions")
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

class Discount(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name="discount")
    value = models.IntegerField(validators=[MaxValueValidator(100),MinValueValidator(0),], verbose_name="Величина скидки")

class Tax(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name="tax")
    value = models.IntegerField(validators=[MaxValueValidator(100),MinValueValidator(0),], verbose_name="Величина налога")
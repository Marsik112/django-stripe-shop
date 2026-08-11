from django.contrib import admin
from .models import Item, Order, OrderItem, Discount, Tax


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    pass

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1

class DiscountInline(admin.TabularInline):
    model = Discount
    extra = 1
    max_num = 1

class TaxInline(admin.TabularInline):
    model = Tax
    extra = 1
    max_num = 1

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    inlines = [OrderItemInline, DiscountInline, TaxInline]


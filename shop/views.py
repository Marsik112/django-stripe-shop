import stripe
from django.shortcuts import render, get_object_or_404
from django.conf import settings
from django.urls import reverse
from django.http import JsonResponse
from .models import Item, Order

def item_page(request, id):
    item = get_object_or_404(Item, id=id)
    context = { 
        'item': item,
        'STRIPE_PUBLISHABLE_KEY': settings.STRIPE_PUBLISHABLE_KEY
    }
    return render(request, 'shop/item.html', context)

stripe.api_key = settings.STRIPE_SECRET_KEY

def create_checkout_session(request, id):

    item = get_object_or_404(Item, id=id)

    checkout_session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[
            {
                'price_data': {
                    "currency": item.currency,
                    'product_data': {
                        'name': item.name,
                        'description' : item.description,
                    },
                    'unit_amount' : int(item.price * 100),
                },
                'quantity' : 1,
            },
        ],
        mode='payment',
        success_url = request.build_absolute_uri(reverse('shop:success')),
        cancel_url = request.build_absolute_uri(reverse('shop:cancel')),
    )
    return JsonResponse({
        'id': checkout_session.id
    })

def success(request):
    return render(request, 'shop/success.html')


def cancel(request):
    return render(request, 'shop/cancel.html')

def create_checkout_session_order(request, id):
    order = get_object_or_404(Order, id=id)
    
    currencies = {
        orderitem.item.currency
        for orderitem in order.positions.all()
    }

    if len(currencies) != 1:
        return JsonResponse(
            {"error": "Все товары в заказе должны иметь одну валюту"},
            status=400,
        )

    currency = currencies.pop()

    line_items = []

    tax = getattr(order, "tax", None)
    tax_rates = []

    if tax and tax.value > 0:
        tax_rate = stripe.TaxRate.create(
            display_name="Налог",
            percentage=tax.value,
            inclusive=False,
        )
        tax_rates = [tax_rate.id]

    for orderitem in order.positions.all():
        line_item ={
        "price_data": {
            "currency": currency,
            "product_data": {
                "name": orderitem.item.name,
            },
            "unit_amount": int(orderitem.item.price * 100),
        },
        "quantity": orderitem.quantity,
    }   
        if tax_rates:
            line_item["tax_rates"]=tax_rates

        line_items.append(line_item)

    discount = getattr(order, "discount", None)

    if discount and discount.value > 0:
        coupon = stripe.Coupon.create(
            percent_off=discount.value,
            duration="once",
        )

        discounts = [
            {
                "coupon": coupon.id
            }
        ]
    else:
        discounts = []



    checkout_session = stripe.checkout.Session.create(
        payment_method_types=["card"],
        line_items=line_items,
        discounts=discounts,
        mode="payment",
        success_url=request.build_absolute_uri(reverse("shop:success")),
        cancel_url=request.build_absolute_uri(reverse("shop:cancel")),
    )

    return JsonResponse({"id": checkout_session.id})


def order_page(request, id):
    order = get_object_or_404(Order, id=id)

    currencies = {
        orderitem.item.currency
        for orderitem in order.positions.all()
    }

    has_multiple_currencies = len(currencies) > 1

    context = {
        "order": order,
        "STRIPE_PUBLISHABLE_KEY": settings.STRIPE_PUBLISHABLE_KEY,
        "has_multiple_currencies": has_multiple_currencies,
    }

    return render(request, "shop/order.html", context)
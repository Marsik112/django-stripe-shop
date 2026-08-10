import stripe
from django.shortcuts import render, get_object_or_404
from django.conf import settings
from django.http import JsonResponse
from .models import Item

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
                    "currency": 'rub',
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
        success_url='http://127.0.0.1:8000/success/',
        cancel_url='http://127.0.0.1:8000/cancel/',
    )
    return JsonResponse({
        'id': checkout_session.id
    })

def success(request):
    return render(request, 'shop/success.html')


def cancel(request):
    return render(request, 'shop/cancel.html')
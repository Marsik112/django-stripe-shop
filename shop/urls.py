from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('item/<int:id>', views.item_page, name="item_page"),
    path('buy/<int:id>', views.create_checkout_session, name="buy_item"),
    path('success/', views.success, name='success'),
    path('cancel/', views.cancel, name='cancel'),
]
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.sales, name='sales'),
    path('about/', views.about, name='sales_about'),
    path('item/<int:pk>/', views.item, name='item'),
    path('sell_item/', views.sell_item, name='sell_item'),
    path('my_items/', views.my_items, name='my_items'),
    path('rooms/', include('room.urls'))
]

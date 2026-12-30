from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Item,Member

# Create your views here.

@login_required
def sales(request):
    item_objects = Item.objects.all()
    unsold_statuses = ['NOT_SOLD', 'Not Sold']
    sold_statuses = ['Sold', 'SOLD']
    return render(request, ('sales.html'), {'item_objects':item_objects, 'sold_statuses':sold_statuses, 'unsold_statuses':unsold_statuses})

@login_required
def about(request):
    return render(request, ('sales_about.html'), {})

@login_required
def item(request, pk):
    item_object = Item.objects.get(id=pk)
    return render(request, 'item.html', {'item_object':item_object})

@login_required
def sell_item(request):

    # member_object = Member.objects.get(id=pk)
    # print(member_object)

    if request.method == 'POST':
        seller_name = request.user.username
        item_name = request.POST.get('selling_item_name')
        price = request.POST.get('selling_item_price')
        description = request.POST.get('selling_item_description')
        image = request.FILES.get('selling_item_image')


        
        # print(price)
        # print("Hello World")

        new_item = Item.objects.create(
            item_name = item_name,
            seller_name = seller_name,
            price = price,
            description = description,
            image = image,
            # member = member_object
        )
        # item_object = Item.objects.get(id= new_item.pk)
        messages.success(request, ('Item has been posted'))
        return redirect('sales')
        # return render(request, 'item.html', {'item_object': item_object} )

    return render(request, ('sell_item.html'), {})


@login_required
def my_items(request):
    current_user = request.user
    username = request.user.username
    user_items = Item.objects.filter(seller_name = current_user)
    return render(request, ('my_items.html'), {'current_user':current_user, 'user_items':user_items})
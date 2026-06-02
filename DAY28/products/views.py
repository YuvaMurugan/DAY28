from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Product

@login_required
def products_view(request):

    products = Product.objects.all()

    return render(
        request,
        'products.html',
        {'products': products}
    )
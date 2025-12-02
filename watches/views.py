from django.shortcuts import render
from .models import Category, Product

def home_page(request):
    categories = Category.objects.all()
    context = {'categories': categories}
    return render(request, 'home-page.html', context)
def category_list(request, pk):
    category = Category.objects.filter(pk=pk).first()
    products = Product.objects.filter(category_id=pk)
    context = {'category': category, 'products': products}
    return render(request, 'categories.html', context)


def detail_page(request, pk):
    product = Product.objects.filter(pk=pk).first()
    return render(request, 'detail-page.html', {'product': product})





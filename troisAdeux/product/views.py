from django.shortcuts import render
from .models import Product
# Create your views here.
def fetchProducts(request):
    products=Product.objects.all
    return render(request,'product/listeproduits.html',{'prod':products})
def detailsporduct(request,idofproduct):
    p=Product.objects.get(id=idofproduct) # select * from product where id=id
    return render(request,'product/detail.html',{'details':p})
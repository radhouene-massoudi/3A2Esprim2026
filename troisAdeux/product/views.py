from django.shortcuts import render,redirect
from .models import Product
from .forms import PrdocutForms
# Create your views here.
def fetchProducts(request):
    products=Product.objects.all
    return render(request,'product/listeproduits.html',{'prod':products})
def detailsporduct(request,idofproduct):
    p=Product.objects.get(id=idofproduct) # select * from product where id=id
    return render(request,'product/detail.html',{'details':p})
def addProduct(request):
    f=PrdocutForms(request.POST)
    if request.method=='POST':
        if f.is_valid():
            f.save()
            return redirect(fetchProducts)
    return render(request,'product/add.html',{'form':f})

def updateProduct(request,y):
    p=Product.objects.get(id=y)
    f=PrdocutForms(request.POST,instance=p)
    if f.is_valid():
            f.save()
            return redirect(fetchProducts)
    else:
            f=PrdocutForms(instance=p)
    return render(request,'product/add.html',{'form':f})
def removeProduct(request,id):
    p=Product.objects.get(id=id)
    p.delete()
    return redirect(fetchProducts)
    
from django.shortcuts import render
from .models import Product

# Create your views here.  
 


def home(request):
    product = Product.objects.all()
    
    context ={
        "product" : product
    }
    return render(request, 'home.html',context)

def itemDetails(request,pk):
    prod = Product.objects.get(id=pk)
    
    return render(request,"itemDetails.html",{"product":prod})

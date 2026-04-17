from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import *
from decimal import Decimal

# Create your views here.

@login_required
def daashboardPage(request):
    return render(request,'pages/daashboard.html')


def registerPage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        user_type = request.POST.get('user_type')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        nid = request.POST.get('nid')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        user_exists = UserModel.objects.filter(username=username, email=email).exists()
        
        if user_exists:
            messages.error(request, 'User already exists with the same username and email.')
            return redirect('register')
        else:
         if password == confirm_password:
            if user_type == 'Admin':
                UserModel.objects.create_superuser(
                    username=username,
                    user_type=user_type,
                    email=email,
                    phone=phone,
                    nid=nid,
                    password=password
                )
                return redirect('login')
              
            else:
             
             UserModel.objects.create_user(
                username=username,
                user_type=user_type,
                email=email,
                phone=phone,
                nid=nid,
                password=password
                )
             return redirect('login')

    return render(request,'account/register.html')


def loginPage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('dashboard')
    return render(request,'account/login.html')


def logoutPage(req):
    logout(req)
    return redirect('login')
    
@login_required
def productPage(req):
    if req.method == 'POST':
        name = req.POST.get('name')
        price = req.POST.get('price')
        quantity =req.POST.get('quantity')

        total = Decimal(price) * Decimal(quantity)
        ProductModel.objects.create(
            name=name,
            price=price,
            quantity=quantity,
            total=total
        )

    data = ProductModel.objects.all()
    context ={
        'products':data
    }
    

    return render(req,'pages/product.html',context)

@login_required
def sellPage(req):
    if req.method == 'POST':
        item_name = req.POST.get('item_name')
        perday_sell = req.POST.get('perday_sell')

        per_month_sell= Decimal(perday_sell) * 30
       
        SellHistoryModel.objects.create(
            item_name=item_name,
            perday_sell=perday_sell,
            per_month_sell=per_month_sell
        )


    data = SellHistoryModel.objects.all()
    context ={
        'sells':data
    }
    return render(req,'pages/sell.html',context)

@login_required
def productEditPage(req,id):
    if req.method == 'POST':
        name = req.POST.get('name')
        price = req.POST.get('price')
        quantity =req.POST.get('quantity')

        total = Decimal(price) * Decimal(quantity)
        ProductModel.objects.update(
            name=name,
            price=price,
            quantity=quantity,
            total=total
        )
        return redirect('product')

    data = ProductModel.objects.get(id=id)
    context ={
        'product':data
    }
    

    return render(req,'pages/product.html',context)

@login_required
def productDeletePage(req,id):
    ProductModel.objects.filter(id=id).delete()
    return redirect('product')

@login_required
def sellEditPage(req,id):
    if req.method == 'POST':
        item_name = req.POST.get('item_name')
        perday_sell = req.POST.get('perday_sell')

        per_month_sell= Decimal(perday_sell) * 30
       
        SellHistoryModel.objects.update(
            item_name=item_name,
            perday_sell=perday_sell,
            per_month_sell=per_month_sell
        )
        return redirect('sell')

    data = SellHistoryModel.objects.get(id=id)
    context ={
        'sell':data
    }
    return render(req,'pages/sell.html',context)

@login_required
def sellDeletePage(req,id):
    SellHistoryModel.objects.filter(id=id).delete()
    return redirect('sell')
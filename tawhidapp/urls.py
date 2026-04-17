from django.urls import path
from .views import *
urlpatterns = [
    path('',loginPage,name='login'),
    path('register/',registerPage,name='register'),
    path('dashboard/',daashboardPage,name='dashboard'),
    path('product/',productPage,name='product'),
    path('sell/',sellPage,name='sell'),
    path('sell-edit/<int:id>/',sellEditPage,name='Editsell'),
    path('sell-delete/<int:id>/',sellDeletePage,name='Deletesell'),
    path('product-Edit/<int:id>/',productEditPage,name='Editproduct'),
    path('product-delete/<int:id>/',productDeletePage,name='Deleteproduct'),
    path('logout/',logoutPage,name='logout'),
]

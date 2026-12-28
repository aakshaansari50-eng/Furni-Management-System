"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('cart/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from myapp import views 


urlpatterns = [
    path('index/', views.index, name='index'),
    path('sindex/', views.sindex, name='sindex'),
    path('about/', views.about, name='about'),
    path('blog/', views.blog, name='blog'),
    path('checkout/', views.checkout, name='checkout'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('fpass/', views.fpass, name='fpass'),
    path('changepass/', views.changepass, name='changepass'),
    path('newpass/', views.newpass, name='newpass'),
    path('otp/', views.otp, name='otp'),
    path('uprofile/', views.uprofile, name='uprofile'),
    path('services/', views.services, name='services'),
    path('shop/', views.shop, name='shop'),
    path('thankyou/', views.thankyou, name='thankyou'),
    path('add/', views.add, name='add'),
    path('view/', views.view, name='view'),
    path('shop/', views.shop, name='shop'),
    path('delete/<int:pk>', views.delete, name='delete'),
    path('edit/<int:pk>', views.edit, name='edit'),
    path('addwish/<int:pk>', views.addwish, name='addwish'),
    path('wishlist', views.wishlist, name='wishlist'),
    path('dewishlist/<int:pk>', views.dewishlist, name='dewishlist'),
    path('addcart/<int:pk>', views.addcart, name='addcart'),
    path('updateqty/<int:pk>', views.updateqty, name='updateqty'),
    path('cart/', views.cart, name='cart'),
    path('decart/<int:pk>', views.decart, name='decart'),
    path('success/', views.success, name='success'),
    path('myorders/', views.myorders, name='myorders'),
    
    

    
]

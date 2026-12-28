from django.db import models
from django.utils import timezone 

# Create your models here.
class User(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField(unique=True)
    mobile=models.BigIntegerField(unique=True)
    password=models.CharField(max_length=10)
    oldpassword=models.CharField(max_length=10,default="")
    profile=models.ImageField(default="",upload_to="profile/")
    usertype=models.CharField(max_length=20,default="customer")

    def __str__(self):
        return f"{self.name}"
    
class Product(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    category={
        ("chair","chair"),
        ("sofa","sofa"),
        ("table","table")
    }
    pcategory=models.CharField(max_length=30,choices=category)
    pname=models.CharField(max_length=30)
    pprice=models.IntegerField()
    pdesc=models.TextField()
    pimage=models.ImageField(default="")
    
    def __str__(self):
        return f"{self.pname}" 
    
class Wishlist(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    ttime=models.DateTimeField(default=timezone.now)
    
    def __str__(self):
            return f"{self.product}" 
    
class Cart(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    ttime=models.DateTimeField(default=timezone.now)
    qty=models.IntegerField(default=1)
    price=models.IntegerField()
    payment=models.BooleanField(default=False)
    

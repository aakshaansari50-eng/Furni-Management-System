from django.shortcuts import render,redirect
from .models import *
import random
from django.core.mail import send_mail
from django.conf import settings
import razorpay
from django.views.decorators.csrf import csrf_exempt

# Create your views here.

def index(request):
    return render(request,"index.html")

def about(request):
    return render(request,"about.html")

def blog(request):
    return render(request,"blog.html")

def checkout(request):
    return render(request,"checkout.html")

def signup(request):
    if request.method=="POST":
        try:
            user=User.objects.get(email=request.POST['email']) # has unique
            msg="Email already Exist!!"
            return render(request,'signup.html',{'msg':msg})
        except:
            if request.POST['password']==request.POST['cpassword']:
                User.objects.create(
                    name=request.POST['name'],
                    email=request.POST['email'],
                    mobile=request.POST['mobile'],
                    password=request.POST['password'], 
                    profile=request.FILES['profile'],
                    usertype=request.POST['usertype']
                )
                msg = "Sign_Up Successfully!!"
                return render(request,'signup.html',{'msg':msg})
            else:
                msg="Password and Confirm Password does not match!!"
                return render(request,'signup.html',{'msg':msg})
    else:
        return render(request,"signup.html")
@csrf_exempt   
def login(request):
    if request.method=="POST":
        try:
            user=User.objects.get(email=request.POST['email'])
            if user.password==request.POST['password']:
                request.session['email']=user.email
                request.session['profile']=user.profile.url
                if user.usertype=="customer":
                    return redirect('index')
                else:
                    return redirect('sindex')
        
            else:
                msg="Password does not match!!"
                return render(request,'login.html',{'msg':msg})
        except:
            msg="Email does not exist!!"
            return render(request,'login.html',{'msg':msg})
    else:
        return render(request,'login.html')
    
def otp(request):
    try:
        uotp=int(request.POST['uotp'])
        otp=int(request.session['otp'])
        
        if otp==uotp:
            del request.session['otp']
            return redirect('newpass')
        else:
            msg="Invalid OTP!!"
            return render(request,'otp.html',{'msg':msg})
    except:
        return render(request,'otp.html')
    
def newpass(request):
    if request.method=="POST":
        try:
            user=User.objects.get(email=request.session['email'])
            
            if request.POST['password']==request.POST['cpassword']:
                user.password=request.POST['password']
                user.save()
                del request.session['email']
                return redirect('login')
            else:
                msg="New Password & Confirm Password does not match!!"
                return render(request,'newpass.html',{'msg':msg})
                
        except:
            pass
    return render(request,'newpass.html')
        
def logout(request):
    del request.session['email']
    del request.session['profile']
    return redirect('login')
    
def fpass(request):
    if request.method=="POST":
        try:
            user=User.objects.get(email=request.POST['email'])
            otp=random.randint(1001,9999)
            subject='OTP for forget-password'
            message='Hi,'+user.name+'your OTP is'+str(otp)
            email_from=settings.EMAIL_HOST_USER
            recipient_list=[user.email,]
            send_mail(subject,message,email_from,recipient_list)
            request.session['email']=user.email
            request.session['otp']=otp
            return render(request,'otp.html')
        except:
            msg="Email does not exist!!"
            return render(request,'fpass.html',{'msg':msg})

    else:
        return render(request,'fpass.html')    
    
def changepass(request):
    if request.method=="POST":
        try:
            user=User.objects.get(email=request.session['email'])

            if user.password == request.POST['oldpassword']:

                if request.POST['password']==request.POST['cpassword']:
                    user.password=request.POST['password']
                    user.save()
                    del request.session['email']

                    msg = "Password Change Successfully!!"
                    return render(request,'login.html',{'msg':msg})

                else:
                    msg="Password and Confirm Password does not match!!"
                    return render(request,'changepass.html',{'msg':msg})

            else:
                msg="Current Password is incorrect!!"
                return render(request,'changepass.html',{'msg':msg})

        except:
            pass

    else:
        return render(request,"changepass.html")
    
def uprofile(request):
    user=User.objects.get(email=request.session['email'])
    if request.method=="POST":
        user.name=request.POST['name']
        user.mobile=request.POST['mobile']
        try:
            user.profile=request.FILES['profile']
            user.save()
            request.session['profile']=user.profile.url 
        except:
            pass    
        user.save()
        if user.usertype=="customer":
            return redirect('index')
        else:
            return redirect('sindex')
    if user.usertype=="customer":
        return render(request,'uprofile.html',{'user':user})   
    else:
        return render(request,'suprofile.html',{'user':user})  
        

def services(request):
    return render(request,"services.html")

def sindex(request):
    return render(request,"sindex.html")


def add(request):
    if request.method=="POST":
        try:
            user=User.objects.get(email=request.session['email'])
            
            Product.objects.create(
                pname=request.POST['pname'],
                pprice=request.POST['pprice'],
                pdesc=request.POST['pdesc'],
                pimage=request.FILES['pimage'],
                pcategory=request.POST['pcategory'],
                user=user
   
            )
            msg="Product Added Successfully!!"
            return render(request,'add.html',{'msg':msg})
        
        except:
            pass
    else:
        return render(request,"add.html")
    
def view(request):
    user=User.objects.get(email=request.session['email'])
    product=Product.objects.filter(user=user)
    return render(request,"view.html",{'product':product})

def edit(request,pk):
    user=User.objects.get(email=request.session['email'])
    product=Product.objects.get(pk=pk)
    if request.method=="POST":
        product.pname=request.POST['pname']
        product.pprice=request.POST['pprice']
        product.pdesc=request.POST['pdesc']
        try:
            product.pimage=request.FILES['pimage']
            product.save()
        except:
            pass
        product.save()
        return redirect('view')
    return render(request,"edit.html",{'product':product})

def delete(request,pk):
    user=User.objects.get(email=request.session['email'])
    product=Product.objects.get(pk=pk)
    product.delete()
    return redirect('sindex')

def shop(request):
    product=Product.objects.all()
    return render(request,'shop.html',{'product':product})

def addwish(request,pk):
    user=User.objects.get(email=request.session['email'])
    product=Product.objects.get(pk=pk)
    Wishlist.objects.create(user=user,product=product)
    return redirect('wishlist')

def wishlist(request):
    user=User.objects.get(email=request.session['email'])
    wishlist=Wishlist.objects.filter(user=user)
    
    request.session['wishlist']=len('wishlist')
    return render(request,"wishlist.html",{'wishlist':wishlist})

def dewishlist(request,pk):
    wishlist=Wishlist.objects.get(pk=pk)
    wishlist.delete()
    return redirect("wishlist")

def addcart(request,pk):
    user=User.objects.get(email=request.session['email'])
    product=Product.objects.get(pk=pk)
    
    Cart.objects.create(user=user,product=product,qty=1,price=product.pprice,payment=False)
    return redirect("cart")

def cart(request):
    net=0
    user=User.objects.get(email=request.session['email'])
    cart=Cart.objects.filter(user=user,payment=False)
    
    request.session['cart']=len('cart')
    for i in cart:
        net+=i.price * i.qty
    print(net)
    
    if net>=2000:
        shipping=0
    else:
        shipping=100
    sc=int(net+shipping)
    
    print("***************",type(sc))
    
    client = razorpay.Client(auth=(settings.RAZORPAY_API_KEY, settings.RAZORPAY_API_SECRET))
    payment = client.order.create({'amount': sc*100, 'currency': 'INR', 'payment_capture': '1'})
    
    context = {
                'payment': payment,
                'cart': cart,
                'net': net,
                'shipping': shipping,
                'sc': sc,
    }
    
    return render(request,"cart.html",{'cart':cart,'net':net,'shipping':shipping,'sc':sc,'context':context})

def decart(request,pk):
    user=User.objects.get(email=request.session['email'])
    cart=Cart.objects.get(pk=pk,user=user,payment=False)
    cart.delete()
    return redirect("cart")
    
def updateqty(request, pk):
    user=User.objects.get(email=request.session['email'])
    cart = Cart.objects.get(pk=pk,user=user,payment=False)

    if request.method == "POST":

        if request.POST['action'] == "increase":
            cart.qty += 1

        elif request.POST['action'] == "decrease":
            if cart.qty > 1:
                cart.qty -= 1

        cart.save()

    return redirect('cart')

def success(request):
    user = User.objects.get(email=request.session['email'])
    cart = Cart.objects.filter(user=user)

    payment_id = request.GET.get('payment_id')
    order_id = request.GET.get('order_id')
    signature = request.GET.get('signature')

    client = razorpay.Client(auth=(settings.RAZORPAY_API_KEY,settings.RAZORPAY_API_SECRET))

    try:
        client.utility.verify_payment_signature({'razorpay_order_id': order_id,'razorpay_payment_id': payment_id,'razorpay_signature': signature})

        payment = client.payment.fetch(payment_id)

        amount = payment['amount'] / 100

        for i in cart:
            i.payment = True
            i.save()

        return render(request, 'success.html', {'order_id': order_id,'payment_id': payment_id,'amount': amount})

    except:
        return redirect('cart')
    
def myorders(request):
    user=User.objects.get(email=request.session['email'])
    cart=Cart.objects.filter(user=user,payment=True)
    return render(request,'myorders.html',{'cart':cart})



def thankyou(request):
    return render(request,"thankyou.html")
from django.shortcuts import render,redirect
from django.contrib.auth import login ,logout,authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import car,Bookcar,allotcar,profile
def home(request):
    return render(request,'home.html')
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username,password=password)
        if user is not None:
            login(request,user)
            messages.success(request,'login successfull')
            return redirect('home')
        else:
           messages.error(request,'please check the details properly')
           return redirect('login')
    return render(request,'user.html')
def admin_login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username,password=password)
        if user is not None:
            if user.is_staff:
                login(request,user)
                return redirect('home')
            else:
                messages.error(request,"sorry you'r not admin/staff")
                return redirect('login')
        else:
           messages.error(request,'please check password | username')
           return redirect('Admin')
    return render(request,'admin.html')
def logout_view(request):
    logout(request)
    return redirect('login')
def Register_view(request):
    if request.method =='POST':
        First_Name = request.POST['name']
        Email=request.POST['email']
        username =request.POST['username']
        password =request.POST['password']
        confirmation_password =request.POST['confirm_password']
        select_user=request.POST['select_user']
        if select_user == 'admin':
            select_user=True
        else :
            select_user=False
        if password == confirmation_password:
            user = User.objects.filter(username=username)
            if user:
                messages.error(request,'username already exist use different')
                return redirect('register')
            else:
                user=User.objects.create_user(
                    username=username,
                    password=password,
                    email=Email,
                    first_name=First_Name,is_staff=select_user)
                user.save()
                messages.success(request,'created account successfully')
                return redirect('login')
        else:
            messages.error(request,'password should same password twice')
            return redirect('register')
    return render(request,'register.html')
def user_dash(request):
    return render(request,'rental.html')
def add_cars(request):
    Addcar=True
    if request.method=="POST":
       Car=request.POST['car_name']
       car_model=request.POST['car_model']
       year=request.POST['car_year']
       seater=request.POST['seater']
       price=request.POST['car_price']
       car_No=request.POST['car_number']
       data=car.objects.create(car=Car,car_No=car_No,car_model=car_model,year=year,seater=seater,price=price)
       data.save()
       return redirect('userdashboard')
    return render(request,'adminactions.html',{'Addcar':Addcar})
def remove_cars(request):
    Remove=car.objects.all()
    return render(request,'adminactions.html',{'Remove':Remove})
def remove_car(request,pk):
    Remove=car.objects.get(id=pk)
    Remove.delete()
    return redirect('removecars')
def create_profile(request):
    analys=True
    return render(request,'adminactions.html',{'analys':analys})
def analys_cars(request):
    analys=Bookcar.objects.all()
    return render(request,'history.html',{'History':analys})
def Book_car(request):
    if request.method=="POST":
        user=request.user
        Start_date=request.POST['period_start']
        end_date=request.POST['period_end']
        pickup_location=request.POST['pickup_location']
        drop_location=request.POST['location']
        seater=request.POST['seater']
        car_info=request.POST['car_info']
        pay_info=request.POST['payment_info']
        data=Bookcar.objects.create(user=user,Start_date=Start_date,end_date=end_date,pickup_location=pickup_location,
            drop_location=drop_location,
            seater=seater,
            car_info=car_info,
            pay_info=pay_info
        )
        data.save()
        return redirect('userdashboard')
    return render(request,'book.html')
def Book_History(request):
    data=Bookcar.objects.filter(user=request.user)
    return render(request,'history.html',{'History':data,})
def cars_check(request):
    data=car.objects.all()
    return render(request,'browse.html',{'Available':data})

def create_profile(request):
    if hasattr(request.user, 'profile'):
        Profile = request.user.profile
        return render(request,'create.html',{'profile':Profile})
    else:
        Profile = None
        if request.method=="POST" :
            Full_Name=request.POST['fullname']
            Address=request.POST['address']
            Number=request.POST['contact']
            driving_L_No=request.POST['license']
            data=profile.objects.create(user=request.user,Full_Name=Full_Name,Address=Address,Number=Number,driving_L_No=driving_L_No)
            data.save()
            return redirect('profile')
    return render(request,'create.html')
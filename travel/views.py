from django.shortcuts import render,redirect
from .models import Booking,Package
def home(request): return render(request,"home.html",{"packages":Package.objects.all()})
def booking(request):
    if request.method=="POST":
        Booking.objects.create(name=request.POST["name"],phone=request.POST["phone"],destination=request.POST["destination"],travel_date=request.POST.get("travel_date") or None,persons=request.POST.get("persons") or 1,message=request.POST.get("message",""))
    return redirect("home")

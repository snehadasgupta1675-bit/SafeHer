import json
from decimal import Decimal
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required,user_passes_test
from django.http import JsonResponse
from django.shortcuts import render,redirect,get_object_or_404
from django.views.decorators.http import require_POST
from .forms import RegisterForm,ContactForm
from .models import EmergencyContact,EmergencyAlert
def home(r): return render(r,"safety/home.html")
def register(r):
 if r.method=="POST":
  f=RegisterForm(r.POST)
  if f.is_valid():
   u=f.save();u.email=f.cleaned_data["email"];u.save();login(r,u);return redirect("dashboard")
 else:f=RegisterForm()
 return render(r,"registration/register.html",{"form":f})
@login_required
def dashboard(r):
 return render(r,"safety/dashboard.html",{"alerts":EmergencyAlert.objects.filter(user=r.user).count(),"contacts":EmergencyContact.objects.filter(user=r.user).count(),"recent":EmergencyAlert.objects.filter(user=r.user)[:5]})
@login_required
def sos(r): return render(r,"safety/sos.html")
@login_required
@require_POST
def trigger_sos(r):
 try:
  d=json.loads(r.body or "{}"); lat=Decimal(str(d["lat"])) if d.get("lat") else None; lng=Decimal(str(d["lng"])) if d.get("lng") else None
 except Exception:return JsonResponse({"ok":False,"message":"Invalid coordinates"},status=400)
 a=EmergencyAlert.objects.create(user=r.user,latitude=lat,longitude=lng)
 return JsonResponse({"ok":True,"id":a.id,"message":"Alert saved in SafeHer. No SMS or emergency call was sent."})
@login_required
def location(r): return render(r,"safety/location.html")
@login_required
def contacts(r):
 if r.method=="POST":
  f=ContactForm(r.POST)
  if f.is_valid(): c=f.save(commit=False);c.user=r.user;c.save();messages.success(r,"Contact added.");return redirect("contacts")
 else:f=ContactForm()
 return render(r,"safety/contacts.html",{"form":f,"items":EmergencyContact.objects.filter(user=r.user)})
@login_required
@require_POST
def delete_contact(r,pk):
 get_object_or_404(EmergencyContact,pk=pk,user=r.user).delete();return redirect("contacts")
@login_required
def voice(r): return render(r,"safety/voice.html")
@login_required
def places(r): return render(r,"safety/places.html")
@login_required
def tips(r): return render(r,"safety/tips.html")
@login_required
def history(r): return render(r,"safety/history.html",{"items":EmergencyAlert.objects.filter(user=r.user)})
@login_required
@user_passes_test(lambda u:u.is_staff)
def management(r): return render(r,"safety/management.html",{"users":__import__("django.contrib.auth.models",fromlist=["User"]).User.objects.count(),"alerts":EmergencyAlert.objects.count(),"contacts":EmergencyContact.objects.count()})

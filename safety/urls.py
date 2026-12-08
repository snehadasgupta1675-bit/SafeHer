from django.urls import path
from django.contrib.auth import views as auth
from . import views
urlpatterns=[
 path("",views.home,name="home"),path("register/",views.register,name="register"),
 path("login/",auth.LoginView.as_view(template_name="registration/login.html"),name="login"),
 path("logout/",auth.LogoutView.as_view(),name="logout"),path("dashboard/",views.dashboard,name="dashboard"),
 path("sos/",views.sos,name="sos"),path("sos/trigger/",views.trigger_sos,name="trigger_sos"),
 path("location/",views.location,name="location"),path("contacts/",views.contacts,name="contacts"),
 path("contacts/delete/<int:pk>/",views.delete_contact,name="delete_contact"),
 path("voice-sos/",views.voice,name="voice"),path("safe-places/",views.places,name="places"),
 path("tips/",views.tips,name="tips"),path("history/",views.history,name="history"),
 path("management/",views.management,name="management")]

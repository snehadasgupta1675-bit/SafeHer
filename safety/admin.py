from django.contrib import admin
from .models import EmergencyContact, EmergencyAlert
admin.site.register(EmergencyContact)
admin.site.register(EmergencyAlert)

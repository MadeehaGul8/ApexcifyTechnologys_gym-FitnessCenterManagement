from django.contrib import admin
from .models import Trainer, FitnessClass, Enrollment

admin.site.register(Trainer)
admin.site.register(FitnessClass)
admin.site.register(Enrollment)

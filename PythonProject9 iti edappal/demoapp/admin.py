from django.contrib import admin
from django.contrib.auth.models import User

from demoapp import models

admin.site.register(models.Student)
admin.site.register(models.poduct)
from django.contrib import admin
from .models import company
class companyadmin(admin.ModelAdmin):
    list_display=['Name','CEO','Location']

admin.site.register(company,companyadmin)

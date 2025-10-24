from django.contrib import admin

from .models import car,Bookcar,allotcar,profile

@admin.register(car)
class carAdmin(admin.ModelAdmin):
    list_display = ['id']
@admin.register(Bookcar)
class BookcarAdmin(admin.ModelAdmin):
    list_display = ['id']
@admin.register(allotcar)
class allotcarAdmin(admin.ModelAdmin):
    list_display = ['id']
 
@admin.register(profile)
class profileAdmin(admin.ModelAdmin):
    list_display = ['id']

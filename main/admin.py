from django.contrib import admin
from .models import KursAriza

@admin.register(KursAriza)
class KursArizaAdmin(admin.ModelAdmin):
    list_display = ('toliq_ism', 'yonalish', 'yosh', 'tajriba_bor', 'yuborilgan_sana')
    list_filter = ('yonalish', 'tajriba_bor', 'yuborilgan_sana')
    search_fields = ('toliq_ism', 'telefon')
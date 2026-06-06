from django.db import models

class KursAriza(models.Model):
    toliq_ism = models.CharField(max_length=100)
    telefon = models.CharField(max_length=20)
    yosh = models.IntegerField()
    yonalish = models.CharField(max_length=50)
    tajriba_bor = models.BooleanField(default=False)
    qoshimcha = models.TextField(blank=True, null=True)
    yuborilgan_sana = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ismi {self.toliq_ism} - Yo'nalishi {self.yonalish}"
    

from django import forms
from django.core.exceptions import ValidationError

class KursArizaForm(forms.Form):
    YONALISH = [
        ("backend", "Backend"),
        ("front", "Frontend"),
        ("diz", "Dizayn")
    ]
    
    toliq_ism = forms.CharField(
        max_length=100,
        label="To'liq ism",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ism va familiyangizni kiriting'
        })
    )
    
    telefon = forms.CharField(
        max_length=20,
        label="Telefon",
        help_text="Format: +998 (XX) XXX-XX-XX",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '+998'
        })
    )
    
    yosh = forms.PositiveIntegerField(
        label="Yosh",
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Yoshingizni kiriting'
        })
    )
    
    yonalish = forms.ChoiceField(
        choices=YONALISH,
        label="Yo'nalish",
        widget=forms.Select(attrs={
            'class': 'form-select'
        })
    )
    
    tajriba_bor = forms.BooleanField(
        label="Tajribangiz bormi?",
        required=False,
        widget=forms.CheckboxInput(attrs={
            'class': 'form-check-input'
        })
    )
    
    qoshimcha = forms.CharField(
        label="Qo'shimcha ma'lumot",
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': 'O\'zingiz haqingizda qo\'shimcha ma\'lumot...'
        })
    )

    def clean_yosh(self):
        yosh = self.cleaned_data.get('yosh')
        if yosh is not None and yosh < 14:
            raise ValidationError("Yosh kamida 14 bo'lishi kerak")
        return yosh

    def clean(self):
        cleaned_data = super().clean()
        yonalish = cleaned_data.get('yonalish')
        tajriba_bor = cleaned_data.get('tajriba_bor')
        qoshimcha = cleaned_data.get('qoshimcha')

        if yonalish == 'backend' and not tajriba_bor:
            if not qoshimcha or not qoshimcha.strip():
                raise ValidationError(
                    "Backend yo'nalishi uchun tajribangiz bo'lmasa, qo'shimcha maydoniga sababini yozishingiz shart."
                )
        
        return cleaned_data
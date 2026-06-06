from django.shortcuts import render, redirect
from .forms import KursArizaForm
from .models import KursAriza


def ariza_view(request):
    if request.method == "POST":
        form = KursArizaForm(request.POST)
        if form.is_valid():
            KursAriza.objects.create(
                toliq_ism=form.cleaned_data['toliq_ism'],
                telefon=form.cleaned_data['telefon'],
                yosh=form.cleaned_data['yosh'],
                yonalish=form.cleaned_data['yonalish'],
                tajriba_bor=form.cleaned_data['tajriba_bor'],
                qoshimcha=form.cleaned_data['qoshimcha']
            )
            return redirect('muvaffaqiyat_url_nomi')
    else:
        form = KursArizaForm()

    return render(request, 'ariza.html', {'form': form})


def success_view(request):
    return render(request, 'success.html')
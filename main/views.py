from django.shortcuts import render, get_object_or_404
from .models import CriminalCode, Constitution, News, StateSymbol

def home(request):
    return render(request, 'home.html')

def criminal_code_detail(request):
    obj = CriminalCode.objects.first()
    return render(request, 'criminal_code_detail.html', {'object': obj})

def constitution_detail(request):
    obj = Constitution.objects.first()
    return render(request, 'constitution_detail.html', {'object': obj})

def news_list(request):
    news_qs = News.objects.all()
    return render(request, 'news_list.html', {'news_list': news_qs})

def news_detail(request, pk):
    news = get_object_or_404(News, pk=pk)
    return render(request, 'news_detail.html', {'news': news})

def state_symbols(request):
    symbols = StateSymbol.objects.all()
    return render(request, 'state_symbols.html', {'symbols': symbols})
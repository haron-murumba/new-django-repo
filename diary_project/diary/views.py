from django.shortcuts import render
from .models import DiaryEntry

# Create your views here.
def home(request):
    entries = DiaryEntry.objects.all().order_by('-created_at')
    return render(request, 'diary/home.html', {'entries': entries})

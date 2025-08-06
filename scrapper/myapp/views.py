from django.shortcuts import render,redirect
import requests
from bs4 import BeautifulSoup
from .models import Link
from django.shortcuts import render, redirect
import requests
from bs4 import BeautifulSoup
from .models import Link

def scrap(request):
    if request.method == "POST":
        site = request.POST.get('scrap', '')
        response = requests.get(site)
        soup = BeautifulSoup(response.text, 'html.parser')
        links = soup.find_all('a')

        for link in links:
            link_address = link.get('href')
            link_text = link.string or 'No text'
            if link_address:
                Link.objects.create(address=link_address, name=link_text)

        return redirect('scrap')  
    store = Link.objects.all()
    return render(request, 'myapp/scraptemp.html', {'store': store})

def delete(request):
    Link.objects.all().delete()
    return redirect('scrap')  # Redirect to the list page after deletion





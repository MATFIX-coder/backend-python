from django.shortcuts import render
import requests

# Create your views here.
def book_detail(request):
    book = {
        'title': 'Мастер и Маргарита',
        'author': 'Михаил Булгаков',
        'year': 1967,
    }
    return render(request, 'catalog/book_detail.html', {'book': book})

def get_breeds():
    response = requests.get('https://dog.ceo/api/breeds/list/all')
    data = response.json()
    return list(data['message'].keys())


def breeds(request):
    return render(request, 'catalog/breeds.html', {'breeds': get_breeds()})

def photos(request):
    text = request.GET.get('breeds', '')
    results = []
    for name in text.split(','):
        name = name.strip()
        if name:
            results.append({'name': name, 'images': get_images(name)})
    return render(request, 'catalog/photos.html', {'results': results})

def get_images(breed):
    response = requests.get(f'https://dog.ceo/api/breed/{breed}/images')
    data = response.json()
    if data['status'] != 'success':
        return []
    return data['message'][:3]
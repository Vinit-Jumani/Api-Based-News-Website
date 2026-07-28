import requests
from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request,"index.html")

def sports(request):
    url = requests.get("https://inshortsapi.vercel.app/news?category=sports")
    sportsdata = url.json()
    print(sportsdata['data'][0]['author'])
    context = {
        'sportsdata':sportsdata['data']
    }
    return render(request,"sports.html",context)

# def sports(request):
#     sports_list = []
#     error_message = None
#
#     try:
#         response = requests.get(
#             "https://inshortsapi.vercel.app/news?category=sports",
#             timeout=5
#         )
#
#         if response.status_code == 200:
#             data = response.json()
#             sports_list = data.get('data', [])
#
#             if not sports_list:
#                 error_message = "No sports news available right now."
#         else:
#             error_message = "API is not available."
#
#     except requests.exceptions.RequestException:
#         error_message = "API is not available."
#
#     context = {
#         'sportsdata': sports_list,
#         'error_message': error_message
#     }
#
#     return render(request, "sports.html", context)

def search(request):
    option = request.POST.get("query")
    url = requests.get("https://inshortsapi.vercel.app/news?category="+option)
    newsdata = url.json()
    print(newsdata['data'][0]['author'])
    context = {
        'newsdata':newsdata['data']
    }
    return render(request,"search.html",context)

def technology(request):
    url = requests.get("https://inshortsapi.vercel.app/news?category=technology")
    techdata = url.json()
    print(techdata['data'][0]['author'])
    context = {
        'techdata':techdata['data']
    }
    return render(request,"technology.html",context)

def contact(requests):
    return render(requests,'contact.html')

def politics(request):
    url = requests.get("https://inshortsapi.vercel.app/news?category=politics")
    politicsdata = url.json()
    print(politicsdata['data'][0]['author'])
    context = {
        'politicsdata':politicsdata['data']
    }
    return render(request,"politics.html",context)
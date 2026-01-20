from django.http import JsonResponse
from .utils import generate_hotspots, predict_crime_risk

def get_hotspots(request):
    data = generate_hotspots()
    return JsonResponse({'hotspots': data})

def predict_api(request):
    lat = float(request.GET.get('lat', 0))
    lng = float(request.GET.get('lng', 0))
    ctype = request.GET.get('type', 'Other')
    hour = int(request.GET.get('hour', 12))
    
    risk, color, score = predict_crime_risk(lat, lng, ctype, hour)
    return JsonResponse({
        'risk': risk,
        'color': color,
        'score': score
    })

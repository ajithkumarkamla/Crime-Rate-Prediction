from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .utils import predict_crime_risk

@login_required
def predict_tool(request):
    result = None
    if request.method == 'POST':
        lat = float(request.POST.get('lat', 0))
        lng = float(request.POST.get('lng', 0))
        ctype = request.POST.get('crime_type', 'Theft')
        hour = int(request.POST.get('hour', 12))
        
        risk_label, color, score = predict_crime_risk(lat, lng, ctype, hour)
        result = {
            'label': risk_label,
            'color': color,
            'score': round(score, 2)
        }
        
    return render(request, 'prediction/predict_tool.html', {'result': result})

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Complaint
from .forms import ComplaintForm
from prediction.utils import predict_crime_risk

@login_required
def file_complaint(request):
    if request.method == 'POST':
        form = ComplaintForm(request.POST, request.FILES)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.user = request.user
            complaint.save()
            return redirect('citizen_dashboard')
    else:
        form = ComplaintForm()
    return render(request, 'complaints/file_complaint.html', {'form': form})

@login_required
def citizen_dashboard(request):
    complaints = Complaint.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'complaints/citizen_dashboard.html', {'complaints': complaints})

@login_required
def police_dashboard(request):
    # Only allow police or admin
    if request.user.role not in ['police', 'admin']:
        return redirect('home')
        
    complaints = Complaint.objects.all().order_by('-created_at')
    return render(request, 'complaints/police_dashboard.html', {'complaints': complaints})

@login_required
def update_status(request, pk):
    if request.user.role not in ['police', 'admin']:
        return redirect('home')
        
    complaint = get_object_or_404(Complaint, pk=pk)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        complaint.status = new_status
        complaint.save()
        return redirect('police_dashboard')
    
    return render(request, 'complaints/update_status.html', {'complaint': complaint})

@login_required
def notifications_view(request):
    return render(request, 'complaints/notifications.html')

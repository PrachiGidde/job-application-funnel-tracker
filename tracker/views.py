from django.shortcuts import render, redirect, get_object_or_404
from .models import Application
from .forms import ApplicationForm
from .utils import calculate_funnel, get_followup_needed

def dashboard(request):
    followups = get_followup_needed()
    followup_ids = set(followups.values_list('id', flat=True))
    context = {
        'funnel': calculate_funnel(),
        'followups': followups,
        'applications': Application.objects.all().order_by('-date_applied'),
        'followup_ids': followup_ids,
    }
    return render(request, 'tracker/dashboard.html', context)

def add_application(request):
    form = ApplicationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('dashboard')
    return render(request, 'tracker/form.html', {'form': form})

def edit_application(request, pk):
    app = get_object_or_404(Application, pk=pk)
    form = ApplicationForm(request.POST or None, instance=app)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('dashboard')
    return render(request, 'tracker/form.html', {'form': form})

def delete_application(request, pk):
    app = get_object_or_404(Application, pk=pk)
    if request.method == 'POST':
        app.delete()
        return redirect('dashboard')
    return render(request, 'tracker/confirm_delete.html', {'application': app})
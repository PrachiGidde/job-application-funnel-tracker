from django.db import connection
from datetime import date, timedelta
from collections import OrderedDict
from .models import Application

STAGE_ORDER = ['Applied', 'Shortlisted', 'Interview', 'Offer']

def calculate_funnel():
    apps = list(Application.objects.exclude(status='Rejected').values_list('status', flat=True))
    total = len(apps) or 1
    funnel = OrderedDict()
    for i, stage in enumerate(STAGE_ORDER):
        reached = sum(1 for s in apps if STAGE_ORDER.index(s) >= i)
        funnel[stage] = {'count': reached, 'percentage': round((reached / total) * 100, 1)}
    return funnel

def get_followup_needed():
    cutoff = date.today() - timedelta(days=7)
    return Application.objects.filter(status='Applied', date_applied__lte=cutoff)
from django.core.management.base import BaseCommand
from tracker.models import Application
from datetime import date, timedelta
import random

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        companies = ['IQVIA', 'Citi', 'HARMAN', 'Zycus', 'Medline', 'Wipro',
                     'IBM', 'Accenture', 'Rockwell', 'CarePay', 'Grexa AI', 'Pucho.ai']
        roles = ['Data Analyst', 'BI Analyst', 'Data Engineer', 'Analytics Intern']
        sources = ['LinkedIn', 'Naukri', 'Referral', 'Company Website', 'Internshala']
        statuses = ['Applied', 'Shortlisted', 'Interview', 'Offer', 'Rejected']
        weights = [40, 25, 20, 5, 10]

        for _ in range(20):
            Application.objects.create(
                company=random.choice(companies),
                role=random.choice(roles),
                source=random.choice(sources),
                date_applied=date.today() - timedelta(days=random.randint(1, 30)),
                status=random.choices(statuses, weights=weights)[0],
            )
        self.stdout.write(self.style.SUCCESS("Seeded 20 applications"))
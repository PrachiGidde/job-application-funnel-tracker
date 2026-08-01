from django.db import models

class Application(models.Model):
    STATUS_CHOICES = [
        ('Applied', 'Applied'),
        ('Shortlisted', 'Shortlisted'),
        ('Interview', 'Interview'),
        ('Offer', 'Offer'),
        ('Rejected', 'Rejected'),
    ]
    SOURCE_CHOICES = [
        ('LinkedIn', 'LinkedIn'),
        ('Naukri', 'Naukri'),
        ('Referral', 'Referral'),
        ('Company Website', 'Company Website'),
        ('Internshala', 'Internshala'),
        ('Other', 'Other'),
    ]
    company = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    source = models.CharField(max_length=30, choices=SOURCE_CHOICES)
    date_applied = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Applied')
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.company} - {self.role}"
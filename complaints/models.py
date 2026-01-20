from django.db import models
from django.conf import settings

class Complaint(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Under Investigation', 'Under Investigation'),
        ('Solved', 'Solved'),
        ('Closed', 'Closed'),
    )
    
    CRIME_TYPES = (
        ('Theft', 'Theft (Section 379)'),
        ('Robbery', 'Robbery (Section 392)'),
        ('Assault', 'Assault (Section 351)'),
        ('Murder', 'Murder (Section 302)'),
        ('Kidnapping', 'Kidnapping (Section 363)'),
        ('Fraud', 'Fraud (Section 420)'),
        ('Other', 'Other'),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    description = models.TextField()
    crime_type = models.CharField(max_length=50, choices=CRIME_TYPES)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    evidence = models.FileField(upload_to='evidence/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.crime_type} - {self.status} (ID: {self.id})"

from django.db import models

from django.utils import timezone

# Create your models here.
class BankBranch(models.Model):
  name = models.CharField(max_length=120)
  bank_name = models.CharField(max_length=120)
  city = models.CharField(max_length=80, default='Port-au-Prince')
  commune = models.CharField(max_length=80, blank=True)
  address = models.CharField(max_length=255, blank=True)
  is_active = models.BooleanField(default=True)

  @property
  def latest_report(self):
    return self.reports.order_by('-created_at').first()

class BranchStatusReport(models.Model):
  branch = models.ForeignKey(BankBranch, related_name='reports', on_delete=models.CASCADE)
  status = models.CharField(max_length=20) # LOW, MEDIUM, FULL, UNKNOWN
  people_waiting = models.PositiveIntegerField(default=0)
  estimated_wait_minutes = models.PositiveIntegerField(default=0)
  note = models.CharField(max_length=255, blank=True)
  source = models.CharField(max_length=20, default='USER')
  created_at = models.DateTimeField(default=timezone.now)
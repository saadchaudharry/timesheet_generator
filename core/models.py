from django.db import models

# Create your models here.
class AuditLog(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    repo_name = models.CharField(max_length=255)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    record_count = models.IntegerField(default=0)
    status = models.CharField(max_length=50, default='Success')
    error_message = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.timestamp} - {self.repo_name} - {self.status}"

class AuditLogItem(models.Model):
    audit_log = models.ForeignKey(AuditLog, related_name='items', on_delete=models.CASCADE)
    activity_type = models.CharField(max_length=100)
    description = models.TextField()
    date = models.CharField(max_length=20) # Keeping as CharField to match format in CSV/JSON easily or could be DateField if we parse.
    # The data["date"] from fetch is string "dd-mm-yyyy". Parsing back to date object is safer.
    # Let's check format_github_date in services: 
    # returns dt.strftime("%d-%m-%Y"), dt.strftime("%H:%M:%S")
    # So it is a string. Logic might be easier to store as string to exactly match CSV output,
    # OR better: store as proper Date/Time fields.
    # User said "save the github data".
    # I'll store as DateField/TimeField for "childtable format" implying database structure.
    # But wait, input is "dd-mm-yyyy" string. I need to parse it if I allow DateField.
    # Let's stick to CharField for Simplicity & Fidelity to the CSV report unless user wants queries.
    # "audit purpose" usually implies querying.
    # Let's check `fetch_github_data` output again.
    # It returns dict with keys: "date" (str dd-mm-yyyy), "from_time" (str HH:MM:SS).
    # I will add helper to parse or just store strings. 
    # Storing strings is safer to avoid parsing errors on edge cases if any, but Date/Time is better DB practice.
    # Given "senior engineer" persona, I should try to store as Date/Time if possible, but "27-10-2023" is easy to parse.
    # However, to be 100% robust and fast with the existing data structure which is ready-for-csv, 
    # I will use CharField for time/date to avoid conversion overhead/errors, 
    # effectively treating it as a "snapshot" of the report data.
    
    date_str = models.CharField(max_length=20, verbose_name="Date")
    time_str = models.CharField(max_length=20, verbose_name="Time")
    subject = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.activity_type} - {self.subject}"

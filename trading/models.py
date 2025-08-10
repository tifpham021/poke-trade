from django.db import models
from django.contrib.auth.models import User

class TradeRequest(models.Model):
    sender = models.ForeignKey(User, related_name='sent_trades', on_delete=models.CASCADE)
    receiver = models.ForeignKey(User, related_name='received_trades', on_delete=models.CASCADE)

    offered_pokemon = models.JSONField()   # offered pokemon of person making the trade request
    requested_pokemon = models.JSONField() # the requested pokemon of the person receiving the request

    status = models.CharField(max_length=10, choices=[
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ], default='pending')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender.username} → {self.receiver.username} ({self.status})"

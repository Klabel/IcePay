from django.db import models

class Session(models.Model):
    date = models.DateField()
    time = models.TimeField()
    base_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_spots = models.IntegerField(default=20)
    available_spots = models.IntegerField(default=20)


    def __str__(self):
        return f"{self.date} {self.time} - {self.available_spots} spots left"

class TicketType(models.Model):
    NAME_CHOICES = [
        ('child', 'Child'),
        ('adult', 'Adult'),
        ('group', 'Group'),
    ]
    name = models.CharField(max_length=10, choices=NAME_CHOICES)
    price_modifier = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return self.get_name_display()

class Booking(models.Model):
    session = models.ForeignKey(Session, on_delete=models.CASCADE)
    ticket_type = models.ForeignKey(TicketType, on_delete=models.CASCADE)
    skates_rental = models.BooleanField(default=False)
    helper_rental = models.BooleanField(default=False)
    skates_size = models.CharField(max_length=10, blank=True, null=True)
    
    # For group tickets
    child_count = models.IntegerField(default=0)
    adult_count = models.IntegerField(default=0)
    
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking {self.id} for {self.session}"

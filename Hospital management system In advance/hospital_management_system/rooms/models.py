from django.db import models

class Room(models.Model):
    ROOM_TYPE_CHOICES = [
        ('General Ward', 'General Ward'),
        ('ICU', 'ICU'),
        ('Private Room', 'Private Room'),
        ('Semi-Private', 'Semi-Private'),
        ('Emergency', 'Emergency'),
    ]
    STATUS_CHOICES = [
        ('Available', 'Available'),
        ('Full', 'Full'),
        ('Maintenance', 'Maintenance'),
    ]

    room_number = models.CharField(max_length=20, unique=True)
    room_type = models.CharField(max_length=50, choices=ROOM_TYPE_CHOICES, default='General Ward')
    floor = models.CharField(max_length=20, default='1st Floor')
    bed_capacity = models.PositiveIntegerField(default=4)
    occupied_beds = models.PositiveIntegerField(default=0)
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2, default=1500.00)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Available')
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['room_number']

    def __str__(self):
        return f"Room {self.room_number} ({self.room_type})"

    @property
    def available_beds(self):
        return max(0, self.bed_capacity - self.occupied_beds)

    def update_occupancy(self):
        if self.occupied_beds >= self.bed_capacity:
            self.status = 'Full'
        elif self.status != 'Maintenance':
            self.status = 'Available'
        self.save()

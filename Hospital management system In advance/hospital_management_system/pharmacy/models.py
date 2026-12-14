from django.db import models

class Medicine(models.Model):
    CATEGORY_CHOICES = [
        ('Tablet', 'Tablet'),
        ('Capsule', 'Capsule'),
        ('Syrup', 'Syrup'),
        ('Injection', 'Injection'),
        ('Ointment', 'Ointment'),
        ('Drops', 'Drops'),
    ]
    STATUS_CHOICES = [
        ('In Stock', 'In Stock'),
        ('Low Stock', 'Low Stock'),
        ('Out of Stock', 'Out of Stock'),
    ]

    name = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Tablet')
    manufacturer = models.CharField(max_length=150, blank=True, default='Sun Pharma')
    price = models.DecimalField(max_digits=10, decimal_places=2, default=50.00)
    stock = models.PositiveIntegerField(default=100)
    batch_number = models.CharField(max_length=50, default='BCH-1001')
    buy_date = models.DateField(auto_now_add=True)
    expiry_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='In Stock')
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.category}) - Stock: {self.stock}"

    def update_status(self):
        if self.stock <= 0:
            self.status = 'Out of Stock'
        elif self.stock < 20:
            self.status = 'Low Stock'
        else:
            self.status = 'In Stock'
        self.save()

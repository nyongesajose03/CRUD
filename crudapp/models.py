from django.db import models
from django.contrib.auth.hashers import make_password

# Create your models here.
class User(models.Model):
    name = models.CharField(max_length=30, verbose_name="Full Name")
    photo = models.ImageField(upload_to="uploads", default="a.png", verbose_name="Profile Photo")
    email = models.EmailField(unique=True, verbose_name="Email Address")
    password = models.CharField(max_length=128, verbose_name="Password")  # Increased length for hash
    mobile_number = models.CharField(max_length=15, verbose_name="Mobile Number")
    date_of_birth = models.DateField(verbose_name="Date of Birth")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if self.password and not self.password.startswith(('pbkdf2_sha256$', 'bcrypt$', 'argon2')):
            self.password = make_password(self.password)
        super().save(*args, **kwargs)
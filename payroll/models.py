from django.db import models
from django.contrib.auth.models import AbstractUser


# Custom User Model

class AuthUserModel(AbstractUser):

    CompanyName=models.CharField(max_length=100,null=True)

    def __str__(self):
        return f"{self.username}-{self.CompanyName}"



# Salary Model

class SalaryModel(models.Model):
    employee_name = models.CharField(max_length=100)
    employee_photo = models.ImageField(upload_to='employee_photos/')
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2)
    hra = models.DecimalField(max_digits=10, decimal_places=2)
    bonus = models.DecimalField(max_digits=10, decimal_places=2)
    tax_percentage = models.PositiveIntegerField()

    gross_salary = models.DecimalField(
        max_digits=10, decimal_places=2, editable=False
    )
    net_salary = models.DecimalField(
        max_digits=10, decimal_places=2, editable=False
    )

    def save(self, *args, **kwargs):
        # Gross Salary Calculation
        self.gross_salary = self.basic_salary + self.hra + self.bonus

        # Net Salary Calculation
        self.net_salary = self.gross_salary - (
            self.gross_salary * self.tax_percentage / 100
        )

        super().save(*args, **kwargs)

    def __str__(self):
        return self.employee_name


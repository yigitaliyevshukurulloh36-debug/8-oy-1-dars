from django.core.validators import MinValueValidator
from phonenumber_field.modelfields import PhoneNumberField
from django.db import models

class Course(models.Model):
    name = models.CharField(max_length=255, verbose_name='Kurs')
    price = models.DecimalField(max_digits=10, decimal_places=2,
                                validators=[MinValueValidator(0)], verbose_name='Narx')
    duration = models.IntegerField(
        validators=[
            MinValueValidator(1, message='0 dan katta raqam kiriting !!!')
        ],
        verbose_name="Davomiyligi"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Kurs"
        verbose_name_plural = "Kurslar"


class Student(models.Model):
    name = models.CharField(max_length=225, verbose_name='Nomi')
    age = models.IntegerField(
        validators=[
            MinValueValidator(7, message="7 yoshdan yuqorilar uchun mumkin !")
        ]
    )
    image = models.ImageField(upload_to='images/', null=True, blank=True, verbose_name="Talaba rasmi")
    address = models.CharField(max_length=225, verbose_name='Manzil 📍')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="students", verbose_name="Kursi")
    phone = PhoneNumberField(
        region='UZ',
        unique=True,
        help_text="Namuna: +998901234567",
        error_messages={
            'invalid': "Iltimos raqamni namunadagidek kiriting !!!",
            'null': "Telefon raqamni kiritish shart.",
        },
        verbose_name="TEL ☎️"
    )
    email = models.EmailField(
        max_length=255,
        unique=True,
        null=True,
        help_text="Namuna misol@gmail.com",
        error_messages={
            'invalid': "Iltimos emailingizni to'g'ri kiriting !!!",
            'unique': "Bu email bilan allaqachin login qilingan !!!",
        },
        verbose_name="Email 📧"

    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "O'quvchi "
        verbose_name_plural = "O'quvchilar"

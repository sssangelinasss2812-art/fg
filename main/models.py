from django.db import models

class FigureSkater(models.Model):
    full_name = models.CharField(max_length=150, verbose_name="Ім'я та прізвище")
    photo = models.ImageField(upload_to='skaters/', blank=True, null=True, verbose_name="Фото")
    achievements = models.TextField(verbose_name="Досягнення")
    description = models.TextField(verbose_name="Опис")

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = "Фігурист"
        verbose_name_plural = "Фігуристи"

from django.db import models


class Land(models.Model):
    name = models.CharField(help_text="Назва або мітка поля")
    size = models.FloatField(help_text="Величина поля (га)")

    def __str__(self):
        return f'Поле "{self.name}" величиною {self.size} га.'

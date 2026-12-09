from django.db import models


class Land(models.Model):
    name = models.CharField(
        help_text="Назва або мітка вашого поля", verbose_name="Назва поля"
    )
    size = models.FloatField(
        help_text="Величина вашого поля в гектарах", verbose_name="Величина поля (га)"
    )

    def __str__(self):
        return f'Поле "{self.name}" величиною {self.size} га.'


class Note(models.Model):
    title = models.CharField(
        max_length=255,
        help_text="Назва або мітка вашої нотатки",
        verbose_name="Назва нотатки",
    )
    contents = models.TextField(
        help_text="Вкажіть, що хочете записати у нотатці", verbose_name="Вміст нотатки"
    )
    created_at = models.DateField(
        auto_now_add=True, verbose_name="Дата створення нотатки"
    )

    def __str__(self):
        return f'Нотатка під назвою "{self.title}", створена {self.created_at.strftime("%d.%m.%Y")}'

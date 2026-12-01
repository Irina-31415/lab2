from django.db import models

class Participant(models.Model):
    full_name = models.CharField("ФИО участника", max_length=150)
    email = models.EmailField("Email", unique=True)
    total_points = models.PositiveIntegerField("Накопленные баллы", default=0)
    total_hours = models.FloatField("Всего часов активности", default=0.0)

    class Meta:
        verbose_name = "Участник"
        verbose_name_plural = "Участники"
        ordering = ['-total_points', '-total_hours']

    def __str__(self):
        return f"{self.full_name} ({self.total_points} баллов)"


class WeeklyTask(models.Model):
    title = models.CharField("Название задания", max_length=200)
    description = models.TextField("Описание и условия")
    target_hours = models.FloatField("Целевое время (часов)")
    reward_points = models.PositiveIntegerField("Награда (баллов)")
    deadline = models.DateField("Срок выполнения")

    class Meta:
        verbose_name = "Еженедельное задание"
        verbose_name_plural = "Еженедельные задания"

    def __str__(self):
        return f"{self.title} (+{self.reward_points} б.)"


class ActivityReport(models.Model):
    STATUS_CHOICES = [
        ('pending', 'На проверке'),
        ('approved', 'Подтверждено'),
        ('rejected', 'Отклонено'),
    ]

    participant = models.ForeignKey(Participant, on_delete=models.CASCADE, verbose_name="Участник")
    task = models.ForeignKey(WeeklyTask, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Задание")
    activity_type = models.CharField("Вид активности (бег, велосипед и т.д.)", max_length=100)
    hours_spent = models.FloatField("Затрачено часов")
    status = models.CharField("Статус проверки", max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField("Дата отправки", auto_now_add=True)

    class Meta:
        verbose_name = "Отчет об активности"
        verbose_name_plural = "Отчеты об активности"

    def __str__(self):
        return f"{self.participant.full_name} — {self.activity_type} ({self.hours_spent} ч.)"

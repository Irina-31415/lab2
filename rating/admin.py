from django.contrib import admin
from .models import Participant, WeeklyTask, ActivityReport

@admin.register(Participant)
class ParticipantAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'total_hours', 'total_points')
    search_fields = ('full_name', 'email')

@admin.register(WeeklyTask)
class WeeklyTaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'target_hours', 'reward_points', 'deadline')

@admin.register(ActivityReport)
class ActivityReportAdmin(admin.ModelAdmin):
    list_display = ('participant', 'activity_type', 'hours_spent', 'task', 'status', 'created_at')
    list_filter = ('status', 'activity_type')

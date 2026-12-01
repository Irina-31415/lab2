from django.http import HttpResponse
from .models import Participant, WeeklyTask

def index(request):
    participants = Participant.objects.all()
    tasks = WeeklyTask.objects.all()

    rows = "".join(
        f"<tr><td>{i+1}</td><td>{p.full_name}</td><td>{p.total_hours} ч.</td><td><b>{p.total_points}</b></td></tr>"
        for i, p in enumerate(participants)
    ) or "<tr><td colspan='4'>Пока нет участников</td></tr>"

    task_items = "".join(
        f"<li><b>{t.title}</b> — цель: {t.target_hours} ч., награда: {t.reward_points} баллов (до {t.deadline})</li>"
        for t in tasks
    ) or "<li>Задания пока не добавлены</li>"

    html = f"""
    <html>
    <head>
        <meta charset="utf-8">
        <title>2100 часов до лета — Рейтинг активности</title>
        <style>
            body {{ font-family: Arial, sans-serif; max-width: 800px; margin: 40px auto; background: #f4f7f6; }}
            .card {{ background: white; padding: 25px; border-radius: 10px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }}
            h1 {{ color: #2c7a7b; }}
            table {{ width: 100%; border-collapse: collapse; margin-top: 15px; }}
            th, td {{ padding: 10px; border-bottom: 1px solid #ddd; text-align: left; }}
            th {{ background: #2c7a7b; color: white; }}
            a.btn {{ display: inline-block; margin-top: 20px; padding: 10px 15px; background: #2c7a7b; color: white; text-decoration: none; border-radius: 5px; }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Система рейтинга «2100 часов до лета»</h1>
            <h2>Таблица лидеров</h2>
            <table>
                <tr><th>Место</th><th>Участник</th><th>Активность</th><th>Баллы</th></tr>
                {rows}
            </table>
            <h2>Актуальные задания</h2>
            <ul>{task_items}</ul>
            <a class="btn" href="/admin/">Перейти в панель администратора</a>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)

from django.contrib import admin
from .models import FigureSkater

admin.site.register(FigureSkater)
admin.site.site_header = "⛸️ Адмінка: Фігурне катання 🏆"
admin.site.site_title = "Спорт — Фігуристи"
admin.site.index_title = "Керування базою фігуристів"
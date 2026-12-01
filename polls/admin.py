from django.contrib import admin
from .models import Question, Choice

# Register your models here.
admin.site.register(Question)
admin.site.register(Choice)

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4

class QuestionAdmin(admin.ModelAdmin):
    list_display = ("question_text", "pub_date")
    inlines = [ChoiceInline]

class ChoiceAdmin(admin.ModelAdmin):
    list_display = (
        "question",
        "choice_text",
        "gpa",
        "sleep",
        "money",
        "happiness"
    )
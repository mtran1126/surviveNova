
from django.contrib import admin
from .models import Question, Choice, Player


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4


class QuestionAdmin(admin.ModelAdmin):
    list_display = ("title", "question_text", "order")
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


# Register your models here.
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice, ChoiceAdmin)
admin.site.register(Player)

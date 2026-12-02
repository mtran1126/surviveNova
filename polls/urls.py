
from django.urls import path, include
from . import views

app_name = "polls"

urlpatterns = [
    path("", views.index, name="index"),
    path("character/", views.character, name="character"),
    path("stats/", views.stats, name="stats"),
    path("scenarios/<int:pk>/", views.ScenariosView.as_view(), name="scenarios"),
    path("results/<int:question_id>/", views.results, name="results"),
    path("<int:question_id>/vote/", views.vote, name="vote"),
    path("results/final/", views.results, name="final_result"),
    path("outcomes/", views.outcomes, name="outcomes"),
]

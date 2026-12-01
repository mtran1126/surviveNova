from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, HttpResponseRedirect
from django.template import loader
from .models import Question, Choice, Player
from django.db.models import F
from django.urls import reverse
from django.views import generic
from decimal import Decimal

def index(request):
    return render(request, "polls/index.html")


def character(request):
    if request.method == "POST":
        name = request.POST.get("character_name", "").strip()

        Player.objects.update_or_create(
            id=1,
            defaults={
                "name": name,
                "gpa": Decimal('4.00'),
                "sleep": 100,
                "money": 100,
                "happiness": 100,
            }
        )

        return redirect("polls:stats")

    return render(request, "polls/character.html")


def stats(request):
    name = request.session.get("character_name")

    if not name:
        return redirect("character")

    first_question = Question.objects.order_by("id").first()

    return render(request, "polls/stats.html", {
        "name": name,
        "first_question": first_question
    })

class ScenariosView(generic.DetailView):
    model = Question
    template_name = "polls/scenarios.html"
    context_object_name = "question"

def results(request, question_id):
    player = Player.objects.get(id=1)

    return render(request, "polls/results.html", {
        "player": player,
        "next_question": question_id
    })

def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    
    choice_id = request.POST.get("choice")

    if choice_id is None:
        return render(request, "polls/scenarios.html", {
            "question": question,
            "error_message": "Please select an option."
        })

    selected_choice = question.choices.get(pk=choice_id)

    player = Player.objects.get(id=1)

    player.gpa += selected_choice.gpa
    player.sleep += selected_choice.sleep
    player.money += selected_choice.money
    player.happiness += selected_choice.happiness

    player.save()
    
    next_question = Question.objects.filter(pk=question.id + 1).first()

    if next_question:
        return redirect("polls:results", question_id=next_question.pk)
    else:
        return redirect("polls:results")
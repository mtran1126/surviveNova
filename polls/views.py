from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, HttpResponseRedirect
from django.template import loader
from .models import Question, Choice, Player
from django.db.models import F
from django.urls import reverse
from django.views import generic
from decimal import Decimal
from .choice_outcomes import CHOICE_OUTCOMES


def update_metrics(request, player):
    request.session["metrics"] = {
        "gpa": float(player.gpa),
        "sleep": player.sleep,
        "money": player.money,
        "happiness": player.happiness,
    }


def index(request):
    return render(request, "polls/index.html")


def character(request):
    if request.method == "POST":
        name = request.POST.get("character_name", "").strip()

        if name:
            player, created = Player.objects.update_or_create(
                id=1,
                defaults={
                    "name": name,
                    "gpa": Decimal('4.00'),
                    "sleep": 100,
                    "money": 100,
                    "happiness": 100,
                }
            )

            request.session["character_name"] = name
            request.session.pop("outcome_message", None)
            request.session.pop("stat_changes", None)

            update_metrics(request, player)

            return redirect("polls:stats")

    return render(request, "polls/character.html")


def stats(request):
    name = request.session.get("character_name")

    if not name:
        return redirect("polls:character")

    first_question = Question.objects.order_by("order").first()

    first_question = Question.objects.order_by("id").first()

    return render(request, "polls/stats.html", {
        "name": name,
        "first_question": first_question
    })


class ScenariosView(generic.DetailView):
    model = Question
    template_name = "polls/scenarios.html"
    context_object_name = "question"


def results(request, question_id=None):
    player = get_object_or_404(Player, id=1)

    update_metrics(request, player)

    return render(request, "polls/results.html", {
        "player": player,
        "next_question": question_id,
        "outcome_message": request.session.get(
            "outcome_message", "Your decision has been made!"
        ),
        "stat_changes": request.session.get("stat_changes", [])
    })


def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)

    choice_id = request.POST.get("choice")

    if choice_id is None:
        return render(request, "polls/scenarios.html", {
            "question": question,
            "error_message": "Please select an option."
        })

    selected_choice = get_object_or_404(
        question.choices, pk=choice_id
    )

    player = get_object_or_404(Player, id=1)

    old_gpa = player.gpa
    old_sleep = player.sleep
    old_money = player.money
    old_happiness = player.happiness

    player.gpa += selected_choice.gpa
    player.sleep += selected_choice.sleep
    player.money += selected_choice.money
    player.happiness += selected_choice.happiness

    player.gpa = max(Decimal('0.00'), min(Decimal('4.00'), player.gpa))
    player.sleep = max(0, min(100, player.sleep))
    player.money = max(0, player.money)
    player.happiness = max(0, min(100, player.happiness))

    player.save()

    changes = [
        ("GPA", player.gpa - old_gpa),
        ("Sleep", player.sleep - old_sleep),
        ("Money", player.money - old_money),
        ("Happiness", player.happiness - old_happiness),
    ]

    stat_changes = []

    for label, change in changes:
        if change != 0:
            if label == "GPA":
                display = f"{change:+.2f}"
            elif label == "Money":
                sign = "+" if change > 0 else "-"
                display = f"{sign}${abs(change)}"
            else:
                display = f"{change:+d}"

            stat_changes.append({
                "label": label,
                "display": display,
                "positive": change > 0
            })

    request.session["outcome_message"] = CHOICE_OUTCOMES.get(
        selected_choice.id,
        "Your decision has been made!"
    )

    request.session["stat_changes"] = stat_changes

    update_metrics(request, player)

    next_question = Question.objects.filter(
        order__gt=question.order
    ).order_by("order").first()

    if next_question:
        return redirect("polls:results", question_id=next_question.pk)
    else:
        return redirect("polls:final_result")


def outcomes(request):
    player = get_object_or_404(Player, id=1)

    update_metrics(request, player)

    return render(request, "polls/outcomes.html", {
        "player": player,
        "gpa": player.gpa,
        "sleep": player.sleep,
        "money": player.money,
        "happiness": player.happiness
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
from .metrics import get_metrics


def player_metrics(request):
    return {"metrics": get_metrics(request)}

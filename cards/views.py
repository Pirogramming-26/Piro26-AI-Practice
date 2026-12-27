from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Count
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Card, Like


def card_list(request):
    cards = (
        Card.objects.select_related('owner')
        .annotate(average=Avg('likes__score'), like_count=Count('likes'))
        .order_by('-id')
    )
    return render(request, 'cards/list.html', {'cards': cards})


@login_required
@require_POST
def card_like(request, card_id):
    card = get_object_or_404(Card, pk=card_id)
    score = int(request.POST['score'])
    Like.objects.create(user=request.user, card=card, score=score)

    result = card.likes.aggregate(average=Avg('score'), count=Count('id'))
    return JsonResponse({'average': round(result['average'], 1), 'count': result['count']})


@login_required
def card_delete(request, card_id):
    card = get_object_or_404(Card, pk=card_id)
    card.delete()
    return redirect('cards:list')

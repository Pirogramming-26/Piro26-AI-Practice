from django.shortcuts import render

from .models import Card


def card_list(request):
    cards = Card.objects.select_related('owner').order_by('-id')
    return render(request, 'cards/list.html', {'cards': cards})

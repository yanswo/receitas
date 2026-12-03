from django.shortcuts import render
from .models import Receita, VotoReceita
from django.shortcuts import redirect
from .forms import ReceitaForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.db import transaction
from django.http import HttpResponseBadRequest
from django.views.decorators.http import require_POST


# Create your views here.
@login_required
def home(request):
    return render(request, 'recipe/home.html')

@login_required
def inserir(request):
    if request.method == 'POST':
       form= ReceitaForm(request.POST, request.FILES)
       if form.is_valid():
           form.save()
           return redirect('home')
    else:
        form= ReceitaForm()
    return render(request, 'recipe/inserirreceita.html', {'form': form})

@login_required
def procurar(request):
    query = request.GET.get('q', '').strip()
    receitas = Receita.objects.all().order_by('-id')

    if query:
        receitas = receitas.filter(name__icontains=query)
    context = {
        'receitas': receitas,
        'query': query,
    }
    return render(request, 'recipe/procurar.html', context)


@login_required
def favoritos(request):
    receitas = request.user.receitas_favoritas.all().order_by('-id')
    return render(request, 'recipe/favoritos.html', {'receitas': receitas})


@login_required
def recipe(request, pk):
    receita = get_object_or_404(Receita, pk=pk)
    voto = VotoReceita.objects.filter(usuario=request.user, receita=receita).values_list('tipo', flat=True).first()
    return render(request, 'recipe/receita.html', {
        'receita': receita,
        'voto_atual': voto,
        'favorita': receita.favoritos.filter(pk=request.user.pk).exists(),
    })

@login_required
@require_POST
def like_receita(request, pk):
    action = request.POST.get('action')
    if action not in (VotoReceita.LIKE, VotoReceita.DESLIKE):
        return HttpResponseBadRequest('Voto inválido.')

    with transaction.atomic():
        receita = Receita.objects.select_for_update().get(pk=pk)
        voto = VotoReceita.objects.filter(usuario=request.user, receita=receita).first()
        if voto is None:
            VotoReceita.objects.create(usuario=request.user, receita=receita, tipo=action)
            if action == VotoReceita.LIKE:
                receita.like += 1
            else:
                receita.deslike += 1
        elif voto.tipo == action:
            if action == VotoReceita.LIKE:
                receita.like = max(0, receita.like - 1)
            else:
                receita.deslike = max(0, receita.deslike - 1)
            voto.delete()
        else:
            if action == VotoReceita.LIKE:
                receita.like += 1
                receita.deslike = max(0, receita.deslike - 1)
            else:
                receita.deslike += 1
                receita.like = max(0, receita.like - 1)
            voto.tipo = action
            voto.save(update_fields=['tipo'])
        receita.save(update_fields=['like', 'deslike'])

    return redirect('detalhesdareceita', pk=pk)


@login_required
@require_POST
def alternar_favorito(request, pk):
    receita = get_object_or_404(Receita, pk=pk)
    if receita.favoritos.filter(pk=request.user.pk).exists():
        receita.favoritos.remove(request.user)
    else:
        receita.favoritos.add(request.user)
    return redirect('detalhesdareceita', pk=pk)



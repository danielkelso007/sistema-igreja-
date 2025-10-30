# gestao/views.py

from django.shortcuts import render, redirect, get_object_or_404
# Garanta que os dois modelos estão importados
from .models import Membro, Evento, Aviso, LancamentoFinanceiro
from django.db.models import Sum, Q
from decimal import Decimal
from django.core.paginator import Paginator
import calendar
from datetime import date


def home(request):
    return render(request, 'home.html')

# --- VIEWS DE MEMBROS ---


def lista_membros(request):
    q = request.GET.get('q', '').strip()
    membros_qs = Membro.objects.all().order_by('nome_completo')
    if q:
        membros_qs = membros_qs.filter(
            Q(nome_completo__icontains=q) | Q(
                email__icontains=q) | Q(telefone__icontains=q)
        )
    paginator = Paginator(membros_qs, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    context = {
        'page_obj': page_obj,
        'request': request,
        'q': q,
    }
    return render(request, 'membros/lista.html', context)


def cadastrar_membro(request):
    if request.method == 'POST':
        Membro.objects.create(
            nome_completo=request.POST.get('nome_completo'),
            email=request.POST.get('email'),
            telefone=request.POST.get('telefone'),
            endereco=request.POST.get('endereco'),
            data_nascimento=request.POST.get(
                'data_nascimento') if request.POST.get('data_nascimento') else None,
            data_conversao=request.POST.get(
                'data_conversao') if request.POST.get('data_conversao') else None
        )
        return redirect('lista_membros')
    return render(request, 'membros/form.html')


def editar_membro(request, membro_id):
    membro = get_object_or_404(Membro, id=membro_id)
    if request.method == 'POST':
        membro.nome_completo = request.POST.get('nome_completo')
        membro.email = request.POST.get('email')
        membro.telefone = request.POST.get('telefone')
        membro.endereco = request.POST.get('endereco')
        data_nascimento = request.POST.get('data_nascimento')
        data_conversao = request.POST.get('data_conversao')
        membro.data_nascimento = data_nascimento if data_nascimento else None
        membro.data_conversao = data_conversao if data_conversao else None
        membro.save()
        return redirect('lista_membros')
    return render(request, 'membros/form.html', {'membro': membro})


def excluir_membro(request, membro_id):
    membro = get_object_or_404(Membro, id=membro_id)
    membro.delete()
    return redirect('lista_membros')


# --- VIEWS DE EVENTOS ---

def lista_eventos(request):
    q = request.GET.get('q', '').strip()
    eventos_qs = Evento.objects.all().order_by('-data')
    if q:
        eventos_qs = eventos_qs.filter(
            Q(nome__icontains=q) | Q(descricao__icontains=q) | Q(
                dirigente__icontains=q) | Q(pregador__icontains=q)
        )
    paginator = Paginator(eventos_qs, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    context = {
        'page_obj': page_obj,
        'request': request,
        'q': q,
    }
    return render(request, 'eventos/lista.html', context)


def cadastrar_evento(request):
    if request.method == 'POST':
        Evento.objects.create(
            nome=request.POST.get('nome'),
            data=request.POST.get('data'),
            horario=request.POST.get('horario'),
            descricao=request.POST.get('descricao'),
            dirigente=request.POST.get('dirigente'),
            pregador=request.POST.get('pregador'),
            louvor=request.POST.get('louvor')
        )
        return redirect('lista_eventos')
    return render(request, 'eventos/form.html')


def editar_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    if request.method == 'POST':
        evento.nome = request.POST.get('nome')
        evento.data = request.POST.get('data')
        evento.horario = request.POST.get('horario')
        evento.descricao = request.POST.get('descricao')
        evento.dirigente = request.POST.get('dirigente')
        evento.pregador = request.POST.get('pregador')
        evento.louvor = request.POST.get('louvor')
        evento.save()
        return redirect('lista_eventos')
    return render(request, 'eventos/form.html', {'evento': evento})


def excluir_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    evento.delete()
    return redirect('lista_eventos')


def lista_avisos(request):
    q = request.GET.get('q', '').strip()
    avisos_qs = Aviso.objects.all().order_by('-data_publicacao')
    if q:
        avisos_qs = avisos_qs.filter(
            Q(titulo__icontains=q) | Q(conteudo__icontains=q)
        )
    paginator = Paginator(avisos_qs, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    context = {
        'page_obj': page_obj,
        'request': request,
        'q': q,
    }
    return render(request, 'avisos/lista.html', context)


def cadastrar_aviso(request):
    if request.method == 'POST':
        Aviso.objects.create(
            titulo=request.POST.get('titulo'),
            conteudo=request.POST.get('conteudo')
        )
        return redirect('lista_avisos')
    return render(request, 'avisos/form.html')


def editar_aviso(request, aviso_id):
    aviso = get_object_or_404(Aviso, id=aviso_id)
    if request.method == 'POST':
        aviso.titulo = request.POST.get('titulo')
        aviso.conteudo = request.POST.get('conteudo')
        aviso.save()
        return redirect('lista_avisos')
    return render(request, 'avisos/form.html', {'aviso': aviso})


def excluir_aviso(request, aviso_id):
    aviso = get_object_or_404(Aviso, id=aviso_id)
    aviso.delete()
    return redirect('lista_avisos')

# 2. ADICIONE AS VIEWS DE FINANÇAS NO FINAL DO ARQUIVO


def lista_financas(request):
    # Agrupamento por trimestre + divisão mensal dentro do trimestre
    qs_all = LancamentoFinanceiro.objects.all().order_by('-data')

    # Totais gerais
    entradas_geral = qs_all.filter(tipo='entrada').aggregate(
        total=Sum('valor'))['total'] or Decimal('0.00')
    saidas_geral = qs_all.filter(tipo='saida').aggregate(
        total=Sum('valor'))['total'] or Decimal('0.00')
    saldo_geral = entradas_geral - saidas_geral

    # Se não houver lançamentos, renderiza normalmente vazio
    if not qs_all.exists():
        context = {
            'page_obj': None,
            'total_entradas': entradas_geral,
            'total_saidas': saidas_geral,
            'saldo_total': saldo_geral,
        }
        return render(request, 'financas/lista.html', context)

    # Determina o intervalo de trimestres (do mais antigo ao mais recente)
    primeiro = qs_all.order_by('data').first().data
    ultimo = qs_all.order_by('-data').first().data

    # Funções auxiliares
    def quarter_of_month(m):
        return (m - 1) // 3 + 1

    def quarter_start_end(year, quarter):
        start_month = 1 + (quarter - 1) * 3
        end_month = start_month + 2
        start = date(year, start_month, 1)
        last_day = calendar.monthrange(year, end_month)[1]
        end = date(year, end_month, last_day)
        return start, end

    quarters = []

    start_year = primeiro.year
    start_quarter = quarter_of_month(primeiro.month)
    end_year = ultimo.year
    end_quarter = quarter_of_month(ultimo.month)

    # Gera lista de (year, quarter) do mais recente ao mais antigo
    y = end_year
    q = end_quarter
    while True:
        # calcula intervalo do trimestre
        start_dt, end_dt = quarter_start_end(y, q)
        lanc_q = qs_all.filter(
            data__gte=start_dt, data__lte=end_dt).order_by('-data')

        # Totais do trimestre
        entradas_q = lanc_q.filter(tipo='entrada').aggregate(
            total=Sum('valor'))['total'] or Decimal('0.00')
        saidas_q = lanc_q.filter(tipo='saida').aggregate(
            total=Sum('valor'))['total'] or Decimal('0.00')
        saldo_q = entradas_q - saidas_q

        # Divisão mensal dentro do trimestre
        months = []
        start_month = start_dt.month
        for m in range(start_month, start_month + 3):
            lanc_m = lanc_q.filter(
                data__month=m, data__year=y).order_by('-data')
            entradas_m = lanc_m.filter(tipo='entrada').aggregate(
                total=Sum('valor'))['total'] or Decimal('0.00')
            saidas_m = lanc_m.filter(tipo='saida').aggregate(
                total=Sum('valor'))['total'] or Decimal('0.00')
            months.append({
                'month': m,
                'name': calendar.month_name[m],
                'lancamentos': lanc_m,
                'entradas': entradas_m,
                'saidas': saidas_m,
                'saldo': entradas_m - saidas_m,
            })

        quarters.append({
            'year': y,
            'quarter': q,
            'start': start_dt,
            'end': end_dt,
            'lancamentos': lanc_q,
            'entradas': entradas_q,
            'saidas': saidas_q,
            'saldo': saldo_q,
            'months': months,
        })

        # condição de parada
        if y == start_year and q == start_quarter:
            break

        # decrementa trimestre
        q -= 1
        if q == 0:
            q = 4
            y -= 1

    # Paginação: um trimestre por página
    paginator = Paginator(quarters, 1)
    page_obj = paginator.get_page(request.GET.get('page'))

    context = {
        'page_obj': page_obj,
        'total_entradas': entradas_geral,
        'total_saidas': saidas_geral,
        'saldo_total': saldo_geral,
        'request': request,
    }
    return render(request, 'financas/lista.html', context)
# gestao/views.py

# ...


def cadastrar_lancamento(request):
    if request.method == 'POST':
        # Se o tipo for 'saida', definimos a categoria como 'despesa' automaticamente
        categoria_valor = request.POST.get('categoria')
        if request.POST.get('tipo') == 'saida':
            categoria_valor = 'despesa'

        LancamentoFinanceiro.objects.create(
            tipo=request.POST.get('tipo'),
            categoria=categoria_valor,  # ADICIONADO
            descricao=request.POST.get('descricao'),
            valor=request.POST.get('valor'),
            data=request.POST.get('data')
        )
        return redirect('lista_financas')
    return render(request, 'financas/form.html')


def editar_lancamento(request, lancamento_id):
    lancamento = get_object_or_404(LancamentoFinanceiro, id=lancamento_id)
    if request.method == 'POST':
        lancamento.tipo = request.POST.get('tipo')

        # Lógica para definir a categoria
        categoria_valor = request.POST.get('categoria')
        if request.POST.get('tipo') == 'saida':
            categoria_valor = 'despesa'
        lancamento.categoria = categoria_valor  # ATUALIZADO

        lancamento.descricao = request.POST.get('descricao')
        lancamento.valor = request.POST.get('valor')
        lancamento.data = request.POST.get('data')
        lancamento.save()
        return redirect('lista_financas')
    return render(request, 'financas/form.html', {'lancamento': lancamento})


def excluir_lancamento(request, lancamento_id):
    lancamento = get_object_or_404(LancamentoFinanceiro, id=lancamento_id)
    lancamento.delete()
    return redirect('lista_financas')


def home(request):
    return render(request, 'home.html')

# --- VIEWS PÚBLICAS ---


def mural_avisos_publico(request):
    avisos = Aviso.objects.all().order_by(
        '-data_publicacao')[:10]  # Pega os 10 avisos mais recentes
    context = {
        'avisos': avisos,
    }
    return render(request, 'publico/mural_publico.html', context)

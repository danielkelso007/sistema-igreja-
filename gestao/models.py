# gestao/models.py

from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
# Usaremos o sistema de usuário do Django
from django.contrib.auth.models import User
from datetime import datetime, date

# Classe Membro


class Membro(models.Model):
    nome_completo = models.CharField(max_length=200)
    data_nascimento = models.DateField(null=True, blank=True)
    endereco = models.CharField(max_length=255, blank=True)
    telefone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(unique=True)
    data_conversao = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.nome_completo

# Classe Evento


class Evento(models.Model):
    nome = models.CharField(max_length=200)
    data = models.DateField()
    horario = models.CharField(max_length=50)
    descricao = models.TextField(blank=True)
    dirigente = models.CharField(max_length=100, blank=True)
    pregador = models.CharField(max_length=100, blank=True)
    louvor = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.nome

# Classe Aviso


class Aviso(models.Model):
    titulo = models.CharField(max_length=200)
    conteudo = models.TextField()
    # Salva a data e hora automaticamente na criação
    data_publicacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo

# Classe LancamentoFinanceiro


class LancamentoFinanceiro(models.Model):
    TIPO_CHOICES = (
        ('entrada', 'Entrada'),
        ('saida', 'Saída'),
    )

    # NOVAS OPÇÕES DE CATEGORIA
    CATEGORIA_CHOICES = (
        ('dizimo', 'Dízimo'),
        ('oferta', 'Oferta'),
        ('outro_e', 'Outra Entrada'),
        ('despesa', 'Despesa'),
    )

    tipo = models.CharField(max_length=7, choices=TIPO_CHOICES)

    # NOVO CAMPO PARA DETALHAR A ENTRADA OU SAÍDA
    categoria = models.CharField(
        max_length=10, choices=CATEGORIA_CHOICES, blank=True, null=True)

    descricao = models.CharField(max_length=255)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data = models.DateField()

    def __str__(self):
        # Usamos 'get_categoria_display' para mostrar o nome legível da categoria
        return f"{self.get_categoria_display() or self.get_tipo_display()} - {self.descricao}"
# --- Regra de Negócio: Criação Automática de Aviso ---
# Esta função será chamada automaticamente sempre que um objeto Evento for salvo


@receiver(post_save, sender=Evento)
def criar_aviso_para_evento(sender, instance, created, **kwargs):
    """
    Cria um Aviso automaticamente quando um novo Evento é cadastrado.
    """
    if created:  # 'created' é True apenas na primeira vez que o objeto é salvo
        titulo_aviso = f"Novo Evento: {instance.nome}"

        # Normaliza instance.data para um objeto date antes de formatar
        data_formatada = None
        data_obj = instance.data
        # Se veio como string (por exemplo, diretamente do POST), tentamos converter
        if isinstance(data_obj, str):
            # formatos comuns: 'YYYY-MM-DD' (HTML date input) e outras variações
            for fmt in ('%Y-%m-%d', '%d/%m/%Y', '%Y/%m/%d'):
                try:
                    data_obj = datetime.strptime(data_obj, fmt).date()
                    break
                except ValueError:
                    continue

        # Se for datetime, transforma em date
        if isinstance(data_obj, datetime):
            data_obj = data_obj.date()

        # Por fim, se tiver strftime disponível, formata; caso contrário, usa str()
        if hasattr(data_obj, 'strftime'):
            data_formatada = data_obj.strftime('%d/%m/%Y')
        else:
            data_formatada = str(data_obj)

        conteudo_aviso = (
            f"Vem aí um novo evento especial na nossa igreja!\n\n"
            f"**Evento:** {instance.nome}\n"
            f"**Data:** {data_formatada}\n"
            f"**Horário:** {instance.horario}\n\n"
            f"{instance.descricao}\n\n"
            f"Participe conosco!"
        )
        Aviso.objects.create(titulo=titulo_aviso, conteudo=conteudo_aviso)

# gestao/models.py

# ...


class LancamentoFinanceiro(models.Model):
    TIPO_CHOICES = (
        ('entrada', 'Entrada'),
        ('saida', 'Saída'),
    )

    # NOVAS OPÇÕES DE CATEGORIA
    CATEGORIA_CHOICES = (
        ('dizimo', 'Dízimo'),
        ('oferta', 'Oferta'),
        ('outro_e', 'Outra Entrada'),
        ('despesa', 'Despesa'),
    )

    tipo = models.CharField(max_length=7, choices=TIPO_CHOICES)

    # NOVO CAMPO PARA DETALHAR A ENTRADA OU SAÍDA
    categoria = models.CharField(
        max_length=10, choices=CATEGORIA_CHOICES, blank=True, null=True)

    descricao = models.CharField(max_length=255)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data = models.DateField()

    def __str__(self):
        # Usamos 'get_categoria_display' para mostrar o nome legível da categoria
        return f"{self.get_categoria_display() or self.get_tipo_display()} - {self.descricao}"

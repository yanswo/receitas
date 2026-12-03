from django.db import models
from django.contrib.auth import get_user_model

# Create your models here.
class Receita(models.Model):
    name = models.CharField(max_length=100)
    ingredients = models.TextField()
    preparationmethod = models.TextField()
    preparationtime = models.IntegerField(null=True, blank=True) #mudei pra ele deixar ser nulo, pra a API não dar erro
    fotos = models.ImageField(upload_to ='receitasfotos/', blank=True, null=True)

    favoritos = models.ManyToManyField(
        get_user_model(),
        related_name='receitas_favoritas',
        blank=True,
    )

    like = models.IntegerField(default = 0)
    deslike = models.IntegerField(default = 0)

   
   

    def __str__(self):
        return self.name


class VotoReceita(models.Model):
    LIKE = 'like'
    DESLIKE = 'deslike'
    OPCOES = ((LIKE, 'Gostei'), (DESLIKE, 'Não gostei'))

    usuario = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    receita = models.ForeignKey(Receita, on_delete=models.CASCADE, related_name='votos')
    tipo = models.CharField(max_length=8, choices=OPCOES)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['usuario', 'receita'],
                name='um_voto_por_usuario_receita',
            ),
        ]

    def __str__(self):
        return f'{self.usuario} - {self.receita} - {self.tipo}'

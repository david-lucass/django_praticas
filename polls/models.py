from django.db import models
from django.utils import timezone
import datetime


# Create your models here.

# Classe Pergunta 
# Adicionei uma variavel que vai receber a data de publicação da perguntas, trazendo também as mais recentes
# Função que ao invés de retornar o id dessa instancia, vai retornar o contéudo da pergunta
class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField('date publisher')

    def __str__(self):
        return self.question_text
    
    def was_published_recently(self):
        return self.pub_date >= timezone.now() - datetime.timedelta(days=1)


# Classe Escolha
# Adicionei um contador, para cada requisição
# Também vai retornar o contéudo da resposta
# E se caso na tabela Question a pergunta criada ou já existente for excluida... todas as respostas ligadas a essa pergunta também serão
class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE) 
    choice_text = models.CharField(max_length = 200)
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text
 
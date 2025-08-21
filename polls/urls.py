from django.urls import path

from . import views

app_name = 'polls'

# Vai direcionar para caminhos especificos da url, como um "mapa detalhado"
urlpatterns = [
    path('', views.index, name='index'),
    path('<int:question_id>/results/', views.results, name='results'),
    path('<int:question_id>/vote/', views.vote, name='vote')
]
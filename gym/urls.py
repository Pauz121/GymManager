from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('registrati/', views.registrati_view, name='registrati'),
    path('', views.index, name='index'),
    path('clienti/', views.list_clienti, name='list_clienti'),
    path('aggiungi_cliente/', views.aggiungi_cliente, name='aggiungi_cliente'),
    path('macchinari/', views.macchinari, name='macchinari'),
    path('aggiungi_macchinario/', views.aggiungi_macchinario, name='aggiungi_macchinario'),
    path('cliente/<int:id_cliente>/', views.dettaglio_cliente, name='dettaglio_cliente'),
    path('cliente/<int:id_cliente>/aggiungi_scheda/', views.aggiungi_scheda, name='aggiungi_scheda'),
    path('scheda/<int:id_scheda>/modifica/', views.modifica_scheda, name='modifica_scheda'),
    path('scheda/<int:id_scheda>/elimina/', views.elimina_scheda, name='elimina_scheda'),
    path('cliente/<int:id_cliente>/aggiungi_piano/', views.aggiungi_piano, name='aggiungi_piano'),
    path('cliente/<int:id_cliente>/aggiungi_foto/', views.aggiungi_foto, name='aggiungi_foto'),
    path('foto/<int:id_foto>/', views.get_foto, name='get_foto'),
]

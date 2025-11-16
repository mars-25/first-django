# urls.py
"""Definiuje wzorce adresów URL dla proj_first."""

from django.urls import path

from . import views

app_name = 'proj_first'

urlpatterns = [
    # Strona główna.
    path('', views.index, name='index'),

    # Wyświetlenie wszystkich tematów.
    path('topics/', views.topics, name='topics'),

    # Strona szczegółowa dotycząca pojedynczego tematu.
    path('topics/<int:topic_id>/', views.topic, name='topic'),

    # Strona przeznaczona do dodawania nowego tematu.
    path('new_topic/', views.new_topic, name='new_topic'),

    # Strona przeznaczona do dowania nowego wpisu.
    path('new_entry/<int:topic_id>)/', views.new_entry, name='new_entry'),

    # Strona przeznaczona do edycji wpisu.
    path('edit_entry/<int:entry_id>/', views.edit_entry, name='edit_entry'),

]
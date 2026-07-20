from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api import EmployerViewsets
from .views import EmployerListe, EmployerAjout, EmployerModifier, EmployerSuprimer
router=DefaultRouter()
router.register(r'employer',EmployerViewsets)
urlpatterns=[
    path('api/', include(router.urls)),
    path('list/',EmployerListe.as_view(), name="liste"),
    path('ajout/', EmployerAjout.as_view(), name="ajout"),
    path('modifier/<int:pk>/', EmployerModifier.as_view(), name="modifier"),
    path('suprimer/<int:pk>/', EmployerSuprimer.as_view(), name="suprimer"),
]

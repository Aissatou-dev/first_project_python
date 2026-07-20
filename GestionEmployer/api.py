from rest_framework import viewsets
from .serializers import EmployerSerializers
from .models import Employer
class EmployerViewsets(viewsets.ModelViewSet):
    serializer_class= EmployerSerializers
    queryset=Employer.objects.all()
from rest_framework.generics import GenericAPIView
from rest_framework import mixins, viewsets
from .models import *
from .serializers import *

class StudentListCreateAPIView(
        GenericAPIView,
        mixins.ListModelMixin,
        mixins.CreateModelMixin):

    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)
    
class RecommendationRequestDetailAPIView(
        GenericAPIView,
        mixins.RetrieveModelMixin,
        mixins.UpdateModelMixin,
        mixins.DestroyModelMixin):

    queryset = RecommendationRequest.objects.all()
    serializer_class = RecommendationRequestSerializer
    lookup_field = "id"

    def get(self, request, id):
        return self.retrieve(request, id=id)

    def put(self, request, id):
        return self.update(request, id=id)

    def delete(self, request, id):
        return self.destroy(request, id=id)
    
class SkillViewSet(viewsets.ModelViewSet):

    queryset = Skill.objects.all()
    serializer_class = SkillSerializer
    http_method_names = ['get', 'post', 'delete']

class RecommendationLetterViewSet(viewsets.ModelViewSet):

    queryset = RecommendationLetter.objects.all()
    serializer_class = RecommendationLetterSerializer
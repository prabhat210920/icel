from rest_framework import generics
from .models import Artifact
from .serializers import ArtifactListSerializer, ArtifactDetailSerializer

class ArtifactListView(generics.ListAPIView):
    queryset = Artifact.objects.all()
    serializer_class = ArtifactListSerializer

class ArtifactDetailView(generics.RetrieveAPIView):
    queryset = Artifact.objects.all()
    serializer_class = ArtifactDetailSerializer
    lookup_field = "artifact_id"
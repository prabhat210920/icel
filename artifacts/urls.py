from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from .views import ArtifactListView, ArtifactDetailView

urlpatterns = [
    path("", ArtifactListView.as_view(), name="artifact-list"),
    path("<str:artifact_id>/", ArtifactDetailView.as_view(), name="artifact-detail"),
]

# if settings.DEBUG:  # only serve media in debug mode
#     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
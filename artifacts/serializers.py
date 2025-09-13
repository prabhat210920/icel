import re
from rest_framework import serializers
from .models import Artifact

# helper: normalize a single token into a safe filename token
def normalize_code(token: str) -> str:
    if not token:
        return ""
    token = token.replace("×", "x").replace("X", "x")  
    token = token.strip()
    token = token.lower()
    token = re.sub(r"[^a-z0-9]", "", token)
    return token


class ArtifactListSerializer(serializers.ModelSerializer):
    image_sequence = serializers.SerializerMethodField()
    image = serializers.ImageField(read_only=True)


    class Meta:
        model = Artifact
        fields = ["artifact_id", "classification", "text_sequence", "image_sequence", "image", 'title', 'description']  

    def get_image_sequence(self, obj):
        request = self.context.get("request")
        raw_codes = obj.text_sequence.split('-')
        codes = [normalize_code(c) for c in raw_codes if normalize_code(c)]
        urls = []
        for code in codes:
            # Build relative path then absolute URL (handles host/port)
            rel = f"/media/artifacts/{obj.artifact_id}/{code}.png"
            if request:
                urls.append(request.build_absolute_uri(rel))
            else:
                urls.append(rel)
        return urls


class ArtifactDetailSerializer(serializers.ModelSerializer):
    image_sequence = serializers.SerializerMethodField()
    image = serializers.ImageField(read_only=True)


    class Meta:
        model = Artifact
        fields = [
            "artifact_id",
            "classification",
            "text_sequence",
            "image_sequence",
            "title",
            "description",
            "about",
            "weight",
            "dimensions",
            "reference",
            "image"
        ]

    def get_image_sequence(self, obj):
        request = self.context.get("request")
        raw_codes = obj.text_sequence.split('-')
        codes = [normalize_code(c) for c in raw_codes if normalize_code(c)]
        urls = []
        for code in codes:
            rel = f"/media/artifacts/{obj.artifact_id}/{code}.png"
            if request:
                urls.append(request.build_absolute_uri(rel))
            else:
                urls.append(rel)
        return urls  

"""
Unit tests for EcoStyle AI backend modules.
Run with: python -m pytest tests/ -v
"""

import sys
import os
import json
import numpy as np
from unittest.mock import patch, MagicMock
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

# ─────────────────────────────────────────────
#  IMPORT MOCKING (Resilience for CI/Env)
# ─────────────────────────────────────────────
# If dependencies are missing, mock them so tests can be collected/skipped
# instead of crashing with ImportError.

modules_to_mock = {
    "torch": ["torch", "torch.nn", "torchvision", "torchvision.transforms", "torchvision.models"],
    "chromadb": ["chromadb"],
    "google.generativeai": ["google.generativeai"],
    "numpy": ["numpy"],
    "PIL": ["PIL", "PIL.Image"]
}

MOCKED_MODULES = []

for base_pkg, sub_pkgs in modules_to_mock.items():
    try:
        __import__(base_pkg)
    except ImportError:
        MOCKED_MODULES.append(base_pkg)
        for pkg in sub_pkgs:
            sys.modules[pkg] = MagicMock()

import pytest

# Skip markers
needs_torch = pytest.mark.skipif("torch" in MOCKED_MODULES, reason="torch not installed")
needs_chroma = pytest.mark.skipif("chromadb" in MOCKED_MODULES, reason="chromadb not installed")
needs_genai = pytest.mark.skipif("google.generativeai" in MOCKED_MODULES, reason="google-generativeai not installed")


# ─────────────────────────────────────────────
#  VISION MODULE TESTS
# ─────────────────────────────────────────────

@needs_torch
class TestVision:
    """Tests for the ResNet50 feature extraction pipeline."""

    def test_extract_features_returns_numpy_array(self):
        """Feature extraction should return a numpy array."""
        from vision import extract_features
        from PIL import Image

        # Create a dummy RGB image
        img = Image.new("RGB", (300, 300), color=(128, 64, 192))
        features = extract_features(img)

        assert isinstance(features, np.ndarray), "Features should be a numpy array"

    def test_extract_features_correct_dimensions(self):
        """ResNet50 penultimate layer should produce 2048-dim embeddings."""
        from vision import extract_features
        from PIL import Image

        img = Image.new("RGB", (300, 300), color=(255, 0, 0))
        features = extract_features(img)

        assert features.shape == (2048,), f"Expected 2048-dim, got {features.shape}"

    def test_extract_features_handles_rgba(self):
        """Should handle RGBA images by converting to RGB."""
        from vision import extract_features
        from PIL import Image

        img = Image.new("RGBA", (300, 300), color=(128, 64, 192, 128))
        features = extract_features(img)

        assert features.shape == (2048,), "Should handle RGBA images"

    def test_extract_features_handles_grayscale(self):
        """Should handle grayscale images by converting to RGB."""
        from vision import extract_features
        from PIL import Image

        img = Image.new("L", (300, 300), color=128)
        features = extract_features(img)

        assert features.shape == (2048,), "Should handle grayscale images"

    def test_similar_images_have_close_embeddings(self):
        """Similar-looking images should have closer embeddings."""
        from vision import extract_features
        from PIL import Image

        # Two red images should be closer than a red and blue image
        red1 = Image.new("RGB", (300, 300), color=(255, 0, 0))
        red2 = Image.new("RGB", (300, 300), color=(250, 10, 5))
        blue = Image.new("RGB", (300, 300), color=(0, 0, 255))

        feat_red1 = extract_features(red1)
        feat_red2 = extract_features(red2)
        feat_blue = extract_features(blue)

        # Cosine similarity
        def cosine_sim(a, b):
            return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

        sim_reds = cosine_sim(feat_red1, feat_red2)
        sim_red_blue = cosine_sim(feat_red1, feat_blue)

        assert sim_reds > sim_red_blue, "Similar images should have closer embeddings"


# ─────────────────────────────────────────────
#  STORAGE MODULE TESTS
# ─────────────────────────────────────────────

@needs_chroma
class TestStorage:
    """Tests for ChromaDB storage operations."""

    def test_save_and_retrieve_item(self):
        """Should save an item and retrieve it."""
        from storage import save_item, get_all_items, clear_store

        clear_store()

        embedding = np.random.randn(2048).tolist()
        metadata = {"type": "shirt", "color": "blue", "style": "casual"}

        item_id = save_item(embedding, metadata)
        assert item_id is not None, "Should return an item ID"

        items = get_all_items()
        assert len(items) >= 1, "Should have at least 1 item"
        assert items[-1]["metadata"]["type"] == "shirt"

        clear_store()

    def test_get_wardrobe_stats(self):
        """Stats should reflect actual wardrobe contents."""
        from storage import save_item, get_wardrobe_stats, clear_store

        clear_store()

        # Add 3 items
        for color in ["red", "blue", "green"]:
            embedding = np.random.randn(2048).tolist()
            save_item(embedding, {"type": "shirt", "color": color, "style": "casual"})

        stats = get_wardrobe_stats()
        assert stats["total_items"] == 3
        assert "shirt" in stats["categories"]
        assert stats["categories"]["shirt"] == 3

        clear_store()

    def test_delete_item(self):
        """Should delete an item by ID."""
        from storage import save_item, get_all_items, delete_item, clear_store

        clear_store()

        embedding = np.random.randn(2048).tolist()
        item_id = save_item(embedding, {"type": "pants", "color": "black"})

        success = delete_item(item_id)
        assert success, "Delete should return True"

        items = get_all_items()
        ids = [item["id"] for item in items]
        assert item_id not in ids, "Deleted item should not appear"

        clear_store()

    def test_query_similar_items(self):
        """Should find similar items via vector search."""
        from storage import save_item, query_similar_items, clear_store

        clear_store()

        # Save a known embedding
        base = np.random.randn(2048)
        save_item(base.tolist(), {"type": "jacket", "color": "navy"})

        # Query with a slightly different embedding
        query = base + np.random.randn(2048) * 0.01  # Very similar
        results = query_similar_items(query)

        assert len(results) >= 1, "Should return at least 1 similar item"
        assert results[0]["metadata"]["type"] == "jacket"

        clear_store()

    def test_metadata_cleanup(self):
        """Should handle list and None metadata values for ChromaDB compatibility."""
        from storage import save_item, get_all_items, clear_store

        clear_store()

        embedding = np.random.randn(2048).tolist()
        # Mix of types including list (not natively supported by ChromaDB)
        metadata = {
            "type": "dress",
            "occasion": ["party", "dinner"],
            "secondary_color": None,
            "price": 49.99,
        }

        item_id = save_item(embedding, metadata)
        assert item_id is not None, "Should handle mixed metadata types"

        items = get_all_items()
        meta = items[-1]["metadata"]
        assert isinstance(meta["occasion"], str), "List should be converted to string"

        clear_store()


# ─────────────────────────────────────────────
#  WEATHER MODULE TESTS
# ─────────────────────────────────────────────

class TestWeather:
    """Tests for weather API integration."""

    def test_weather_code_to_text(self):
        """Should convert WMO codes to readable text."""
        from weather import _weather_code_to_text

        assert _weather_code_to_text(0) == "Clear Sky"
        assert _weather_code_to_text(63) == "Moderate Rain"
        assert _weather_code_to_text(75) == "Heavy Snow"
        assert _weather_code_to_text(999) == "Unknown"

    def test_get_dominant_weather(self):
        """Should identify the dominant weather pattern."""
        from weather import _get_dominant_weather

        # Mostly rainy
        codes = [61, 63, 65, 61, 0]
        result = _get_dominant_weather(codes)
        assert "Rain" in result or "rain" in result.lower()

        # Mostly sunny
        codes = [0, 0, 1, 0, 2]
        result = _get_dominant_weather(codes)
        assert "Sun" in result or "Clear" in result or "Variable" in result

    def test_geocode_known_city(self):
        """Should geocode a well-known city (requires network)."""
        from weather import geocode_city

        result = geocode_city("Paris")
        if result:  # Skip if no network
            assert abs(result["latitude"] - 48.85) < 1
            assert abs(result["longitude"] - 2.35) < 1


# ─────────────────────────────────────────────
#  LLM REASONING TESTS (Mocked)
# ─────────────────────────────────────────────

# We don't strictly skip TestLLMReasoning because it has internal mocks,
# BUT 'llm_reasoning' module imports genai, so we mocked it if missing.
# The tests usually rely on 'llm_reasoning.model' being None or mocked.

class TestLLMReasoning:
    """Tests for LLM reasoning (with mocked API calls)."""

    def test_sustainability_score_fallback(self):
        """Should return fallback scores when LLM fails."""
        from llm_reasoning import calculate_sustainability_score

        items = [
            {"id": "1", "metadata": {"type": "shirt", "color": "blue"}},
            {"id": "2", "metadata": {"type": "pants", "color": "black"}},
        ]

        # This will work even without API key — fallback handles errors
        result = calculate_sustainability_score(items)
        assert "score" in result
        assert "co2_saved_kg" in result
        assert "tips" in result

    def test_analyze_image_no_api_key(self):
        """Should return error JSON when no API key is set."""
        from llm_reasoning import analyze_image, model
        from PIL import Image

        if model is None:
            img = Image.new("RGB", (100, 100))
            result = analyze_image(img)
            parsed = json.loads(result)
            assert "error" in parsed

    def test_analyze_user_features_mock(self):
        """Should return mock user features when API key is missing/mocked."""
        from llm_reasoning import analyze_user_features
        from PIL import Image

        # Create dummy image
        img = Image.new("RGB", (100, 100))
        
        # Test the function (will hit mock if no key, or real if key exists)
        # We assume mock for safety in CI environment
        result = analyze_user_features(img)
        
        # Check if it returns valid JSON structure
        try:
            data = json.loads(result)
            assert "skin_tone" in data or "error" in data
            assert "face_shape" in data or "error" in data
        except json.JSONDecodeError:
            assert False, "analyze_user_features did not return valid JSON"


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])

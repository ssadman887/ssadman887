"""Tests for data export."""

import json
import csv
from pathlib import Path
import tempfile

from map_scraper.models import Business, DataFormat
from map_scraper.export import DataExporter


def test_export_csv():
    """Test CSV export."""
    businesses = [
        Business(
            name="Business 1",
            location="City 1",
            email="business1@example.com",
        ),
        Business(
            name="Business 2",
            location="City 2",
            email="business2@example.com",
        ),
    ]
    
    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = Path(tmpdir) / "output.csv"
        result = DataExporter.export(businesses, str(output_path), DataFormat.CSV)
        
        assert Path(result).exists()
        assert result.endswith(".csv")
        
        # Verify content
        with open(result) as f:
            reader = csv.DictReader(f)
            rows = list(reader)
            assert len(rows) == 2
            assert rows[0]["name"] == "Business 1"
            assert rows[1]["email"] == "business2@example.com"


def test_export_json():
    """Test JSON export."""
    businesses = [
        Business(
            name="Business 1",
            location="City 1",
            email="business1@example.com",
        ),
    ]
    
    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = Path(tmpdir) / "output.json"
        result = DataExporter.export(businesses, str(output_path), DataFormat.JSON)
        
        assert Path(result).exists()
        assert result.endswith(".json")
        
        # Verify content
        with open(result) as f:
            data = json.load(f)
            assert data["metadata"]["count"] == 1
            assert len(data["businesses"]) == 1
            assert data["businesses"][0]["name"] == "Business 1"


def test_export_jsonl():
    """Test JSONL export."""
    businesses = [
        Business(
            name="Business 1",
            location="City 1",
        ),
        Business(
            name="Business 2",
            location="City 2",
        ),
    ]
    
    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = Path(tmpdir) / "output.jsonl"
        result = DataExporter.export(businesses, str(output_path), DataFormat.JSONL)
        
        assert Path(result).exists()
        assert result.endswith(".jsonl")
        
        # Verify content
        lines = []
        with open(result) as f:
            for line in f:
                lines.append(json.loads(line))
        
        assert len(lines) == 2
        assert lines[0]["name"] == "Business 1"
        assert lines[1]["name"] == "Business 2"

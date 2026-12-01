"""Data export functionality."""

import json
import csv
import logging
from typing import List
from pathlib import Path

from map_scraper.models import Business, DataFormat


logger = logging.getLogger(__name__)


class DataExporter:
    """Export business data in various formats."""

    @staticmethod
    def export(
        businesses: List[Business],
        output_path: str,
        format: DataFormat = DataFormat.CSV
    ) -> str:
        """
        Export businesses to file.

        Args:
            businesses: List of Business objects.
            output_path: Path where to save the file.
            format: Export format (CSV, JSON, JSONL).

        Returns:
            Path to exported file.
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        if format == DataFormat.CSV:
            return DataExporter._export_csv(businesses, output_path)
        elif format == DataFormat.JSON:
            return DataExporter._export_json(businesses, output_path)
        elif format == DataFormat.JSONL:
            return DataExporter._export_jsonl(businesses, output_path)
        else:
            raise ValueError(f"Unsupported format: {format}")

    @staticmethod
    def _export_csv(businesses: List[Business], output_path: Path) -> str:
        """Export to CSV."""
        if not businesses:
            logger.warning("No businesses to export")
            return str(output_path)

        # Ensure .csv extension
        output_path = output_path.with_suffix(".csv")

        fieldnames = [
            "name",
            "location",
            "address",
            "city",
            "country",
            "latitude",
            "longitude",
            "email",
            "phone",
            "website",
            "category",
            "rating",
            "reviews_count",
            "source",
            "scraped_at",
        ]

        with open(output_path, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()

            for business in businesses:
                row = {}
                for field in fieldnames:
                    value = getattr(business, field, "")
                    row[field] = value if value is not None else ""

                writer.writerow(row)

        logger.info(f"Exported {len(businesses)} businesses to CSV: {output_path}")
        return str(output_path)

    @staticmethod
    def _export_json(businesses: List[Business], output_path: Path) -> str:
        """Export to JSON."""
        # Ensure .json extension
        output_path = output_path.with_suffix(".json")

        data = {
            "metadata": {
                "count": len(businesses),
                "version": "1.0",
            },
            "businesses": [b.to_dict() for b in businesses],
        }

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        logger.info(f"Exported {len(businesses)} businesses to JSON: {output_path}")
        return str(output_path)

    @staticmethod
    def _export_jsonl(businesses: List[Business], output_path: Path) -> str:
        """Export to JSONL (JSON Lines)."""
        # Ensure .jsonl extension
        output_path = output_path.with_suffix(".jsonl")

        with open(output_path, "w", encoding="utf-8") as f:
            for business in businesses:
                json.dump(business.to_dict(), f, ensure_ascii=False)
                f.write("\n")

        logger.info(f"Exported {len(businesses)} businesses to JSONL: {output_path}")
        return str(output_path)

import csv
import os

from django.core.management.base import BaseCommand
from django.conf import settings
from scholarships.models import Scholarship


class Command(BaseCommand):
    help = "Import scholarships from CSV file"

    def handle(self, *args, **kwargs):

        file_path = os.path.join(
            settings.BASE_DIR,
            "data",
            "scholarships_filtered_466-2.csv"
        )

        count = 0

        with open(file_path, "r", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            for row in reader:

                name = row.get("scholarship_name", "").strip()

                if not name:
                    continue

                provider = row.get("provider", "").strip()

                Scholarship.objects.update_or_create(
                    name=name,
                    provider=provider,
                    defaults={
                        "scholarship_type": row.get("scholarship_type", ""),
                        "state": row.get("state", ""),
                        "course": row.get("course_category", ""),
                        "category": "",
                        "annual_income_limit": (
                            int(float(row["annual_income_limit"]))
                            if row.get("annual_income_limit", "").strip()
                            else None
                        ),
                        "amount": row.get("scholarship_amount", "")[:100],
                        "description": row.get("description", ""),
                        "official_link": (
                            row.get("application_url", "")
                            or row.get("official_source_url", "")
                        ),
                        "eligibility_criteria": row.get("eligibility_criteria", ""),
                        "required_documents": row.get("required_documents", ""),
                        "last_verified_date": row.get("last_verified_date_in_source", ""),
                    }
                )

                count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully imported {count} scholarships!"
            )
        )
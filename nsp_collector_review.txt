
from pathlib import Path
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from django.core.management.base import BaseCommand

from scholarships.models import Scholarship, PendingUpdate


NSP_URL = "https://scholarships.gov.in/All-Scholarships"


class Command(BaseCommand):
    help = "Collect scholarship listings from the saved NSP webpage"

    def handle(self, *args, **options):

        self.stdout.write("Reading saved NSP webpage...")

        html_file = Path("nsp_page.html")

        if not html_file.exists():
            self.stderr.write(
                self.style.ERROR("nsp_page.html was not found.")
            )
            return

        html = html_file.read_text(encoding="utf-8")

        soup = BeautifulSoup(html, "html.parser")

        headings = soup.find_all("h6")

        found = 0
        created = 0
        existing_count = 0
        duplicate_count = 0

        for heading in headings:

            name = heading.get_text(" ", strip=True)

            if not name:
                continue

            if name.lower().startswith("academic year"):
                continue

            found += 1

            container = heading.parent

            details = container.get_text(
                " ",
                strip=True
            )

            pdf_links = []

            for anchor in container.find_all(
                "a",
                href=True
            ):
                link = urljoin(
                    NSP_URL,
                    anchor["href"]
                )

                if link.lower().split("?")[0].endswith(".pdf"):
                    pdf_links.append(link)

            # Check existing scholarship records.
            existing = Scholarship.objects.filter(
                name__iexact=name
            ).first()

            if existing:
                existing_count += 1
                continue

            # Avoid creating duplicate pending records.
            already_collected = PendingUpdate.objects.filter(
                name__iexact=name,
                source_name="National Scholarship Portal"
            ).exists()

            if already_collected:
                duplicate_count += 1
                continue

            notes = (
                "Information collected from the saved official "
                "NSP webpage.\n\n"
                "Listing details:\n"
                + details
                + "\n\nOfficial PDF links:\n"
                + "\n".join(pdf_links)
            )

            PendingUpdate.objects.create(
                name=name,
                source_name="National Scholarship Portal",
                source_url=NSP_URL,
                official_link=NSP_URL,
                update_type="New",
                status="Pending",
                admin_notes=notes,
            )

            created += 1

        self.stdout.write("")
        self.stdout.write(
            self.style.SUCCESS("NSP collection completed!")
        )

        self.stdout.write(f"Listings found: {found}")
        self.stdout.write(f"New pending records: {created}")
        self.stdout.write(f"Already in database: {existing_count}")
        self.stdout.write(f"Previously collected: {duplicate_count}")

        self.stdout.write(
            "Existing scholarship records were not modified."
        )


import re
import certifi
import requests

from io import BytesIO
from urllib.parse import urlparse

from pypdf import PdfReader
from django.core.management.base import BaseCommand

from scholarships.models import PendingUpdate


class Command(BaseCommand):
    help = "Automatically download and extract official scholarship PDF guidelines"

    def add_arguments(self, parser):
        parser.add_argument(
            "--ids",
            nargs="+",
            type=int,
            help="Specific PendingUpdate IDs to process"
        )

    def handle(self, *args, **options):

        if options["ids"]:
            records = PendingUpdate.objects.filter(
                id__in=options["ids"],
                status="Pending"
            )
        else:
            records = PendingUpdate.objects.filter(status="Pending")

        session = requests.Session()
        session.headers.update({
            "User-Agent": "Mozilla/5.0 ScholarMatch/1.0"
        })

        for record in records:

            self.stdout.write(f"\nProcessing: {record.name}")

            text = record.admin_notes or ""
            links = re.findall(r'https?://[^\s<>"\']+', text)

            if record.official_link:
                links.append(record.official_link)

            pdf_links = []

            for link in links:
                link = link.rstrip(".,);]")
                domain = urlparse(link).hostname or ""

                if (
                    domain.lower() == "scholarships.gov.in"
                    and ".pdf" in urlparse(link).path.lower()
                    and link not in pdf_links
                ):
                    pdf_links.append(link)

            if not pdf_links:
                self.stdout.write(
                    self.style.WARNING("No official PDF links found.")
                )
                continue

            extracted_sections = []

            for url in pdf_links:

                self.stdout.write(f"Downloading: {url}")

                try:
                    response = session.get(
                        url,
                        timeout=(10, 40),
                        verify=certifi.where()
                    )
                    response.raise_for_status()

                    if len(response.content) > 15 * 1024 * 1024:
                        raise ValueError("PDF is larger than 15 MB.")

                    if not response.content.startswith(b"%PDF"):
                        raise ValueError("Downloaded file is not a valid PDF.")

                    reader = PdfReader(BytesIO(response.content))
                    pages_text = []

                    for page_number, page in enumerate(reader.pages, 1):
                        page_text = page.extract_text() or ""

                        if page_text.strip():
                            pages_text.append(
                                f"\n--- Page {page_number} ---\n{page_text}"
                            )

                    extracted_text = "\n".join(pages_text)

                    if not extracted_text.strip():
                        raise ValueError("No readable text found in PDF.")

                    extracted_sections.append(
                        f"\nPDF SOURCE: {url}\n{extracted_text}"
                    )

                    self.stdout.write(
                        self.style.SUCCESS(
                            f"Extracted {len(reader.pages)} pages."
                        )
                    )

                except Exception as error:
                    self.stdout.write(
                        self.style.WARNING(
                            f"Could not process PDF: {error}"
                        )
                    )

            if extracted_sections:
                record.admin_notes = (
                    (record.admin_notes or "")
                    + "\n\n========== AUTOMATICALLY EXTRACTED GUIDELINES ==========\n"
                    + "\n".join(extracted_sections)
                )

                record.save(update_fields=["admin_notes"])

                self.stdout.write(
                    self.style.SUCCESS(
                        f"Saved extracted text for ID {record.id}."
                    )
                )

        session.close()

        self.stdout.write(
            self.style.SUCCESS("\nPDF extraction process completed.")
        )

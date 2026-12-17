
from django.core.management.base import BaseCommand
from django.db import transaction
from scholarships.models import Scholarship


MANUAL_CLASSIFICATIONS = {

    "Alpasankhyak Post-Maitrik Chhaatravrtti Yojana": "Scholarship",
    "Bhagwan Birsa Munda Lakshya Siddhi Yojana": "Scholarship",
    "Economic Help To Sahariya Tribal Girl Students (Class 11 And 12)": "Scholarship",
    "Economic Help To Tribal Girls For Higher Education (College Level)": "Scholarship",
    "Encouragement Scheme for Taking Admission in Science and Contemporary Subjects": "Scholarship",
    "Financial Assistance for Education (HPBOCWWB)": "Educational Assistance",
    "Financial Assistance for Education to the Wards of Beedi/Cine/IOMC/LSDM Workers – Pre & Post-Matric": "Scholarship",
    'Financial Assistance to ST Students under "Gagan Bharari Shiksha Yojana"': "Educational Assistance",
    "Gagan Bharari Shiksha Yojana for SC Students": "Educational Assistance",
    "Gaon Ki Beti": "Scholarship",
    "Gargi Sanskrit Balika Chhaatravrtti Yojana": "Scholarship",
    "Haryana Merit Cum Means Scheme For Minority": "Scholarship",
    "Incentives for Meritorious Children (Students) of Workers (10th and 12th Class) (HBOCWWB)": "Scholarship",
    "Indira Gandhi Utkrisht Chattervriti Yojana": "Scholarship",
    "Junior Merit (Class - 11 To 12)": "Scholarship",
    "Kishore Vaigyanik Protsahan Yojana": "Fellowship",
    "Lakshya Scheme": "Scholarship",
    "Maintenance Allowance To Backward Class Students Under Training In Sainik Schools": "Educational Assistance",
    "Medhavi Putra/Putri Chhatravritti Yojana": "Scholarship",
    "Merit Cum Means Linked Financial Assistance Scheme": "Educational Assistance",
    "Mukhya Mantri Vidyarthi Kalyan Yojana": "Scholarship",
    "Mukhyamantri Atyant Pichhda Varg Medhavriti Yojana": "Scholarship",
    "Mukhyamantri Chhaatrvrtti Yojana": "Scholarship",
    "Mukhyamantri Medhavi Vidhyarti Yojana": "Fee Reimbursement",
    "Mukhyamantri Yuva Swavalamban Yojana": "Scholarship",
    "Pichda Varg Post Matric Chhatravritti": "Scholarship",
    "Reimbursement of Tuition Fee and Transport Facility to Scheduled Castes Students Studying in Technical Institutions in Haryana": "Fee Reimbursement",
    "Revised Education Scheme For Children Of Artisans/Weavers Of Handicrafts And Handloom Departments": "Scholarship",
    "Sant Ravidaas Shiksha Protsaahan Yojana": "Scholarship",
    "Scheme For Residential Education For Students in High Schools in Targeted Areas (SHRESHTA): Mode 1 - SHRESHTA Schools (Best CBSE Private Residential Schools)": "Scholarship",
    "Sero Positive Illness Scheme": "Scholarship",
    "SMILE - Comprehensive Rehabilitation For Welfare Of Transgender Persons": "Scholarship",
    "Sudama Shishyavritti Scheme (Class 11th and 12th)": "Scholarship",
    "Super 5000": "Scholarship",
    "Top Class Education For Students With Disabilities": "Scholarship",
    "Vikramaditya Yojna": "Scholarship",
    "Welfare Measures for Children of Labourers": "Educational Assistance",

    # Final four manually reviewed records
    "Post Matric Students of Class 11th &12th ( Scheduled Caste)": "Scholarship",
    "Private Tuition Assistance to Socially and Educationally Backward Class Students Studying in Science Stream of Class 11 & 12": "Educational Assistance",
    'Scheme for Economic Empowerment of De-notified, Nomadic and Semi-Nomadic Tribes - "Educational Empowerment" Component': "Other Government Scheme",
    "Scheme For Study In Abroad": "Scholarship",
}


def classify_scheme(scholarship):

    name = (scholarship.name or "").lower()
    scheme_type = (scholarship.scholarship_type or "").lower()

    # 1. Manual classification
    if scholarship.name in MANUAL_CLASSIFICATIONS:
        return MANUAL_CLASSIFICATIONS[scholarship.name]

    # 2. Fellowship
    if "fellowship" in name:
        return "Fellowship"

    # 3. Fee reimbursement
    fee_keywords = [
        "fee reimbursement",
        "tuition fee reimbursement",
        "reimbursement of fees",
        "reimbursement of college fees",
        "fee waiver",
        "tuition fee waiver",
        "freeship",
        "free education",
        "free ship",
        "tuition fees and examination fees",
        "tuition fee and examination fee",
    ]

    if any(keyword in name for keyword in fee_keywords):
        return "Fee Reimbursement"

    # 4. Scholarship
    scholarship_keywords = [
        "scholarship",
        "chatravriti",
        "chhatravriti",
        "chhatrvrtti",
        "chhaatravrtti",
        "chattervriti",
        "shishyavritti",
        "merit-cum-means",
    ]

    if (
        any(keyword in name for keyword in scholarship_keywords)
        or "scholarship" in scheme_type
    ):
        return "Scholarship"

    # 5. Other government schemes
    other_keywords = [
        "stipend",
        "hostel",
        "interest subsidy",
        "loan subsidy",
        "remedial coaching",
        "coaching",
        "internship programme",
        "internship program",
    ]

    if any(keyword in name for keyword in other_keywords):
        return "Other Government Scheme"

    # 6. Educational assistance
    assistance_keywords = [
        "educational assistance",
        "education assistance",
        "financial assistance",
        "student assistance",
        "educational aid",
        "education aid",
        "maintenance allowance",
        "book grant",
        "welfare measures",
    ]

    if any(keyword in name for keyword in assistance_keywords):
        return "Educational Assistance"

    return "Unclassified"


class Command(BaseCommand):

    help = "Classify scholarship and government scheme records"

    def handle(self, *args, **kwargs):

        counts = {
            "Scholarship": 0,
            "Fee Reimbursement": 0,
            "Educational Assistance": 0,
            "Fellowship": 0,
            "Other Government Scheme": 0,
            "Unclassified": 0,
        }

        with transaction.atomic():

            for scholarship in Scholarship.objects.all():

                category = classify_scheme(scholarship)

                scholarship.scheme_category = category

                scholarship.save(
                    update_fields=["scheme_category"]
                )

                counts[category] += 1

        self.stdout.write("\nFINAL SCHEME CLASSIFICATION")
        self.stdout.write("--------------------------------")

        for category, count in counts.items():
            self.stdout.write(f"{category}: {count}")

        self.stdout.write("--------------------------------")

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully classified {sum(counts.values())} records!"
            )
        )

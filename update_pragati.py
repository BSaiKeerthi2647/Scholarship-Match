
from scholarships.models import PendingUpdate

# Pragati Degree
degree = PendingUpdate.objects.get(id=6)

degree.provider = "All India Council for Technical Education (AICTE)"
degree.scholarship_type = "Merit Based Scholarship"
degree.state = "All India"
degree.course = "AICTE-approved Technical Degree"
degree.amount = "₹50,000 per year"

degree.description = (
    "Scholarship for female students admitted to the first year "
    "of an AICTE-approved technical degree course or second year "
    "through lateral entry. Maximum two girls per family. "
    "Family income must be below ₹8 lakh per annum. "
    "Scholarship amount is ₹50,000 per year, up to 4 years for "
    "first-year admission and 3 years for lateral entry. "
    "Students receiving another Central Government, State "
    "Government or AICTE-sponsored scholarship are not eligible."
)

degree.eligibility_criteria = (
    "Female student AND maximum two girl children per family "
    "AND family income below ₹8 lakh per annum "
    "AND admission in first year of AICTE-approved technical "
    "Degree course OR second year through lateral entry "
    "AND not receiving another Central/State Government or "
    "AICTE-sponsored scholarship."
)

degree.official_link = (
    "https://scholarships.gov.in/public/schemeGuidelines/"
    "AICTE/AICTE_2010_G.pdf"
)

degree.admin_notes = (
    (degree.admin_notes or "")
    + "\n\nEligibility reference: AICTE Pragati Degree FAQ and "
    "Specifications, both dated 2020-21. "
    "NSP listing shows 2026 application dates: opened 01-06-2026; "
    "student application deadline 30-11-2026. "
    "Historical eligibility rules require current-year verification "
    "before approval."
)

degree.save()


# Pragati Diploma
diploma = PendingUpdate.objects.get(id=7)

diploma.provider = "All India Council for Technical Education (AICTE)"
diploma.scholarship_type = "Merit Based Scholarship"
diploma.state = "All India"
diploma.course = "AICTE-approved Technical Diploma"
diploma.amount = "₹50,000 per year"

diploma.description = (
    "Scholarship for female students admitted to the first year "
    "of an AICTE-approved technical diploma course or second year "
    "through lateral entry. Maximum two girls per family. "
    "Family income must be below ₹8 lakh per annum. "
    "Scholarship amount is ₹50,000 per year, up to 3 years for "
    "first-year admission and 2 years for lateral entry. "
    "Students receiving another Central Government, State "
    "Government or AICTE-sponsored scholarship are not eligible."
)

diploma.eligibility_criteria = (
    "Female student AND maximum two girl children per family "
    "AND family income below ₹8 lakh per annum "
    "AND admission in first year of AICTE-approved technical "
    "Diploma course OR second year through lateral entry "
    "AND not receiving another Central/State Government or "
    "AICTE-sponsored scholarship."
)

diploma.official_link = (
    "https://scholarships.gov.in/public/schemeGuidelines/"
    "AICTE/AICTE_2011_G.pdf"
)

diploma.admin_notes = (
    (diploma.admin_notes or "")
    + "\n\nEligibility reference: AICTE Pragati Diploma FAQ and "
    "Specifications, both dated 2020-21. "
    "NSP listing shows 2026 application dates: opened 01-06-2026; "
    "student application deadline 30-11-2026. "
    "Historical eligibility rules require current-year verification "
    "before approval."
)

diploma.save()

print("Pragati Degree and Diploma records updated successfully.")
print("Both records remain Pending.")

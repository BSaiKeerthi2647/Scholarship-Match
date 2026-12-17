
from django.db import models


class Scholarship(models.Model):

    name = models.CharField(max_length=200)
    provider = models.CharField(max_length=200)
    scholarship_type = models.CharField(max_length=100)

    # Location and basic eligibility
    state = models.CharField(max_length=100, blank=True)
    course = models.CharField(max_length=100)
    category = models.CharField(max_length=100, blank=True)
    annual_income_limit = models.IntegerField(null=True, blank=True)

    # Scholarship details
    amount = models.CharField(max_length=100)
    description = models.TextField()
    official_link = models.URLField(blank=True)

    # Existing eligibility information
    eligibility_criteria = models.TextField(blank=True)
    required_documents = models.TextField(blank=True)
    last_verified_date = models.CharField(max_length=50, blank=True)

    # Type of government educational opportunity
    SCHEME_CATEGORY_CHOICES = [
        ("Scholarship", "Scholarship"),
        ("Fee Reimbursement", "Fee Reimbursement"),
        ("Educational Assistance", "Educational Assistance"),
        ("Fellowship", "Fellowship"),
        ("Other Government Scheme", "Other Government Scheme"),
        ("Unclassified", "Unclassified"),
    ]

    scheme_category = models.CharField(
        max_length=40,
        choices=SCHEME_CATEGORY_CHOICES,
        default="Unclassified"
    )

    # Structured financial benefit
    benefit_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )

    benefit_period = models.CharField(
        max_length=20,
        choices=[
            ("Annual", "Annual"),
            ("Semester", "Semester"),
            ("Monthly", "Monthly"),
            ("One-Time", "One-Time"),
            ("Unknown", "Unknown"),
        ],
        default="Unknown"
    )

    # Scholarship combination rules
    combination_status = models.CharField(
        max_length=20,
        choices=[
            ("Allowed", "Allowed"),
            ("Not Allowed", "Not Allowed"),
            ("Unknown", "Unknown"),
        ],
        default="Unknown"
    )

    combination_conditions = models.TextField(blank=True)
    official_rule_source = models.URLField(blank=True)
    last_rule_verified = models.DateField(null=True, blank=True)

    # Category eligibility
    CATEGORY_RULE_CHOICES = [
        ("Any", "Any Category"),
        ("Specific", "Specific Categories"),
        ("Unknown", "Not Verified"),
    ]

    category_rule_status = models.CharField(
        max_length=20,
        choices=CATEGORY_RULE_CHOICES,
        default="Unknown"
    )

    eligible_categories = models.JSONField(default=list, blank=True)

    # Gender eligibility
    GENDER_CHOICES = [
        ("Any", "Any Gender"),
        ("Female", "Female"),
        ("Male", "Male"),
        ("Unknown", "Not Verified"),
    ]

    gender_requirement = models.CharField(
        max_length=20,
        choices=GENDER_CHOICES,
        default="Unknown"
    )

    # Disability eligibility
    DISABILITY_CHOICES = [
        ("Not Required", "Not Required"),
        ("Required", "Required"),
        ("Unknown", "Not Verified"),
    ]

    disability_requirement = models.CharField(
        max_length=20,
        choices=DISABILITY_CHOICES,
        default="Unknown"
    )

    minimum_disability_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True
    )

    # Academic marks requirements
    minimum_10th_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True
    )

    minimum_12th_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True
    )

    minimum_cgpa = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        null=True,
        blank=True
    )

    cgpa_scale = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        null=True,
        blank=True
    )

    academic_requirement_notes = models.TextField(blank=True)

    # Official eligibility verification
    VERIFICATION_CHOICES = [
        ("Unverified", "Unverified"),
        ("Partially Verified", "Partially Verified"),
        ("Officially Verified", "Officially Verified"),
    ]

    eligibility_verification_status = models.CharField(
        max_length=30,
        choices=VERIFICATION_CHOICES,
        default="Unverified"
    )

    eligibility_source = models.URLField(blank=True)

    last_eligibility_verified = models.DateField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.name
    
class PendingUpdate(models.Model):

    UPDATE_TYPE_CHOICES = [
        ("New", "New Scholarship"),
        ("Update", "Update Existing Scholarship"),
    ]

    STATUS_CHOICES = [
        ("Pending", "Pending Review"),
        ("Approved", "Approved"),
        ("Rejected", "Rejected"),
    ]

    # Existing scholarship, if this is an update
    existing_scholarship = models.ForeignKey(
        Scholarship,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="pending_updates"
    )

    # Collected scholarship information
    name = models.CharField(max_length=200)
    provider = models.CharField(max_length=200, blank=True)
    scholarship_type = models.CharField(max_length=100, blank=True)
    scheme_category = models.CharField(
    max_length=50,
    choices=Scholarship._meta.get_field("scheme_category").choices,
    blank=True,
    default=""
)
    state = models.CharField(max_length=100, blank=True)
    course = models.CharField(max_length=100, blank=True)
    amount = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    official_link = models.URLField(blank=True)
    eligibility_criteria = models.TextField(blank=True)

    # Source information
    source_name = models.CharField(max_length=200, blank=True)
    source_url = models.URLField(blank=True)

    # Review information
    update_type = models.CharField(
        max_length=20,
        choices=UPDATE_TYPE_CHOICES,
        default="New"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    admin_notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.name} - {self.status}"


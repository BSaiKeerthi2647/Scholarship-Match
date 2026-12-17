
from django.contrib import admin
from .models import Scholarship, PendingUpdate


@admin.register(Scholarship)
class ScholarshipAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "provider",
        "scheme_category",
        "state",
        "eligibility_verification_status",
        "combination_status",
    )

    list_filter = (
        "scheme_category",
        "state",
        "category_rule_status",
        "gender_requirement",
        "disability_requirement",
        "eligibility_verification_status",
        "combination_status",
    )

    search_fields = (
        "name",
        "provider",
        "eligibility_criteria",
    )

    readonly_fields = ()

    fieldsets = (
        ("Basic Information", {
            "fields": (
                "name",
                "provider",
                "scholarship_type",
                "scheme_category",
                "state",
                "course",
            )
        }),

        ("Financial Details", {
            "fields": (
                "amount",
                "benefit_amount",
                "benefit_period",
                "annual_income_limit",
            )
        }),

        ("Category and Personal Eligibility", {
            "fields": (
                "category_rule_status",
                "eligible_categories",
                "gender_requirement",
                "disability_requirement",
                "minimum_disability_percentage",
            )
        }),

        ("Academic Requirements", {
            "fields": (
                "minimum_10th_percentage",
                "minimum_12th_percentage",
                "minimum_cgpa",
                "cgpa_scale",
                "academic_requirement_notes",
            )
        }),

        ("Combination Rules", {
            "fields": (
                "combination_status",
                "combination_conditions",
                "official_rule_source",
                "last_rule_verified",
            )
        }),

        ("Verification", {
            "fields": (
                "eligibility_verification_status",
                "eligibility_source",
                "last_eligibility_verified",
                "eligibility_criteria",
                "required_documents",
                "last_verified_date",
            )
        }),

        ("Additional Information", {
            "fields": (
                "description",
                "official_link",
            )
        }),
    )
@admin.register(PendingUpdate)
class PendingUpdateAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "provider",
        "scholarship_type",
        "scheme_category",
        "update_type",
        "source_name",
        "status",
        "created_at",
    )

    list_filter = (
        "scheme_category",
        "status",
        "update_type",
        "source_name",
    )

    search_fields = (
        "name",
        "provider",
        "source_name",
    )

    readonly_fields = (
        "created_at",
        "reviewed_at",
    )

    actions = ["approve_updates", "reject_updates"]

    @admin.action(description="Approve selected updates")
    def approve_updates(self, request, queryset):
        from django.utils import timezone
        from django.contrib import messages
        from django.db import transaction

        approved = 0
        skipped = 0

        for pending in queryset.filter(status="Pending"):

            if not all([
                pending.name,
                pending.provider,
                pending.scholarship_type,
                pending.course,
                pending.amount,
                pending.description,
                pending.official_link or pending.source_url,
            ]):
                skipped += 1
                continue

            try:
                with transaction.atomic():

                    if pending.update_type == "Update":
                        scholarship = pending.existing_scholarship

                        if not scholarship:
                            skipped += 1
                            continue

                        scholarship.name = pending.name
                        scholarship.provider = pending.provider
                        scholarship.scholarship_type = pending.scholarship_type
                        scholarship.scheme_category = pending.scheme_category or "Unclassified"
                        scholarship.state = pending.state
                        scholarship.course = pending.course
                        scholarship.amount = pending.amount
                        scholarship.description = pending.description
                        scholarship.official_link = (
                            pending.official_link or pending.source_url
                        )

                        if pending.eligibility_criteria:
                            scholarship.eligibility_criteria = (
                                pending.eligibility_criteria
                            )

                        scholarship.save()

                    else:
                        duplicate = Scholarship.objects.filter(
                            name__iexact=pending.name,
                            provider__iexact=pending.provider
                        ).exists()

                        if duplicate:
                            skipped += 1
                            continue

                        Scholarship.objects.create(
                            name=pending.name,
                            provider=pending.provider,
                            scholarship_type=pending.scholarship_type,
                            state=pending.state,
                            course=pending.course,
                            amount=pending.amount,
                            description=pending.description,
                            official_link=(
                                pending.official_link or pending.source_url
                            ),
                            eligibility_criteria=pending.eligibility_criteria,
                            scheme_category=pending.scheme_category or "Unclassified",
                        )

                    pending.status = "Approved"
                    pending.reviewed_at = timezone.now()
                    pending.save(
                        update_fields=["status", "reviewed_at"]
                    )

                    approved += 1

            except Exception:
                skipped += 1

        self.message_user(
            request,
            f"{approved} approved, {skipped} skipped.",
            level=messages.SUCCESS if approved else messages.WARNING
        )

    @admin.action(description="Reject selected updates")
    def reject_updates(self, request, queryset):
        from django.utils import timezone

        count = queryset.filter(status="Pending").update(
            status="Rejected",
            reviewed_at=timezone.now()
        )

        self.message_user(
            request,
            f"{count} pending updates rejected."
        )


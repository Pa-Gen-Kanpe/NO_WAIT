from django.contrib import admin

from .models import BankBranch, BranchStatusReport


class BranchStatusReportInline(admin.TabularInline):
    model = BranchStatusReport
    extra = 0
    fields = (
        "status",
        "people_waiting",
        "estimated_wait_minutes",
        "note",
        "source",
        "created_at",
    )
    readonly_fields = ("created_at",)
    ordering = ("-created_at",)
    show_change_link = True


@admin.register(BankBranch)
class BankBranchAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "bank_name",
        "city",
        "commune",
        "is_active",
        "latest_status",
        "latest_people_waiting",
        "latest_wait_time",
    )
    list_filter = ("is_active", "bank_name", "city", "commune")
    search_fields = ("name", "bank_name", "city", "commune", "address")
    ordering = ("bank_name", "name")
    list_editable = ("is_active",)
    readonly_fields = (
        "latest_status",
        "latest_people_waiting",
        "latest_wait_time",
        "latest_report_date",
    )
    inlines = (BranchStatusReportInline,)

    fieldsets = (
        (
            "Informations de l’agence",
            {
                "fields": (
                    "name",
                    "bank_name",
                    "city",
                    "commune",
                    "address",
                    "is_active",
                )
            },
        ),
        (
            "Dernier rapport",
            {
                "fields": (
                    "latest_status",
                    "latest_people_waiting",
                    "latest_wait_time",
                    "latest_report_date",
                ),
                "classes": ("collapse",),
            },
        ),
    )

    @admin.display(description="Dernier statut")
    def latest_status(self, obj):
        report = obj.latest_report
        return report.status if report else "Aucun rapport"

    @admin.display(description="Personnes en attente")
    def latest_people_waiting(self, obj):
        report = obj.latest_report
        return report.people_waiting if report else 0

    @admin.display(description="Temps d’attente")
    def latest_wait_time(self, obj):
        report = obj.latest_report
        if not report:
            return "Non disponible"
        return f"{report.estimated_wait_minutes} min"

    @admin.display(description="Date du dernier rapport")
    def latest_report_date(self, obj):
        report = obj.latest_report
        return report.created_at if report else None


@admin.register(BranchStatusReport)
class BranchStatusReportAdmin(admin.ModelAdmin):
    list_display = (
        "branch",
        "status",
        "people_waiting",
        "estimated_wait_minutes",
        "source",
        "created_at",
    )
    list_filter = ("status", "source", "created_at", "branch__bank_name")
    search_fields = (
        "branch__name",
        "branch__bank_name",
        "branch__city",
        "branch__commune",
        "note",
    )
    autocomplete_fields = ("branch",)
    date_hierarchy = "created_at"
    ordering = ("-created_at",)
    readonly_fields = ("created_at",)

    fieldsets = (
        (
            "Agence et statut",
            {
                "fields": (
                    "branch",
                    "status",
                    "people_waiting",
                    "estimated_wait_minutes",
                )
            },
        ),
        (
            "Informations complémentaires",
            {
                "fields": ("note", "source", "created_at"),
            },
        ),
    )
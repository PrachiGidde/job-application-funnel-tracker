# Job Application Funnel Tracker

A Django + MySQL web application that applies funnel-analysis methodology to job search tracking — treating each application as a lead moving through stages (Applied → Shortlisted → Interview → Offer), with automated audit logging and conversion-rate analytics.

## Why I Built This

While running a high-volume job search, I was tracking 50+ applications manually in a spreadsheet and kept losing track of which ones needed follow-up. I applied the same funnel drop-off analysis I used in my Sales Funnel & Revenue Leakage project to my own application pipeline — but built it as a full-stack web app instead of a static report.

## Features

- **Full CRUD** — add, edit, delete job applications through Django forms
- **Funnel dashboard** — visual stage-wise conversion percentages (Applied → Shortlisted → Interview → Offer)
- **Automated follow-up flagging** — surfaces applications sitting at "Applied" for 7+ days with no response
- **MySQL trigger-based audit trail** — every status change is automatically logged to a history table at the database level, with zero extra application code
- **Live search & filter** — client-side JS filtering by company, role, and status
- **Stored procedure** — funnel counts computed via a MySQL stored procedure, called directly from Django

## Tech Stack

- **Backend:** Django, Python
- **Database:** MySQL — schema via Django ORM, plus a hand-written trigger and stored procedure
- **Frontend:** HTML, CSS, vanilla JavaScript (no framework — deliberately kept lightweight)

## Database Design

\`\`\`
tracker_application (Django-managed)
├── company, role, source, date_applied, status, notes

application_status_history (raw SQL)
├── application_id (FK → tracker_application.id, ON DELETE CASCADE)
├── old_status, new_status, changed_at
\`\`\`

**Trigger** (`log_status_change`): Fires `AFTER UPDATE` on `tracker_application`. Whenever `status` changes, it automatically inserts a row into `application_status_history` — giving a full audit trail without any Python-side logging code.

**Stored procedure** (`get_funnel_counts`): Returns stage-wise counts, called from Django via `connection.cursor().execute("CALL get_funnel_counts()")`.

## Funnel Logic

Conversion percentages are calculated in Python using list operations and generator expressions rather than relying purely on the ORM's aggregation — a deliberate choice to make the data-structure logic explicit and inspectable:

\`\`\`python
STAGE_ORDER = ['Applied', 'Shortlisted', 'Interview', 'Offer']

def calculate_funnel():
    apps = list(Application.objects.exclude(status='Rejected').values_list('status', flat=True))
    total = len(apps) or 1
    funnel = OrderedDict()
    for i, stage in enumerate(STAGE_ORDER):
        reached = sum(1 for s in apps if STAGE_ORDER.index(s) >= i)
        funnel[stage] = {'count': reached, 'percentage': round((reached / total) * 100, 1)}
    return funnel
\`\`\`

## Known Limitation

The `status` field tracks only the *current* stage per application, not full stage history — so funnel percentages assume linear progression and don't account for applications rejected mid-funnel at different stages. The `application_status_history` table (populated via the trigger) is the foundation for extending this into true multi-stage funnel tracking, but that logic isn't built out yet.

## Setup

\`\`\`bash
git clone https://github.com/PrachiGidde/job-application-funnel-tracker.git
cd job-application-funnel-tracker
python -m venv venv
venv\Scripts\activate
pip install django mysqlclient
\`\`\`

Create the database and run the trigger/procedure SQL, then:

\`\`\`bash
python manage.py migrate
python manage.py seed_data
python manage.py runserver
\`\`\`

## Related Projects

- **Sales Funnel & Revenue Leakage Analysis** — SQL/Python/Power BI, surfaced ₹2.69M in recoverable revenue leakage from 8,800+ CRM records
- **ETL Data Quality Monitoring Pipeline** — Python/SQL/Tableau/Airflow, 60% cycle time reduction across 541,000+ records

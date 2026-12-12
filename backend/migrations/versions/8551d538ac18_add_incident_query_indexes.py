
"""add incident query indexes

Revision ID: 8551d538ac18
Revises: cb32e614c77d
"""

from alembic import op

revision = "8551d538ac18"
down_revision = "cb32e614c77d"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_index(
        "ix_incidents_severity",
        "incidents",
        ["severity"],
    )
    op.create_index(
        "ix_incidents_service",
        "incidents",
        ["service"],
    )
    op.create_index(
        "ix_incidents_created_at",
        "incidents",
        ["created_at"],
    )


def downgrade() -> None:
    op.drop_index("ix_incidents_created_at", table_name="incidents")
    op.drop_index("ix_incidents_service", table_name="incidents")
    op.drop_index("ix_incidents_severity", table_name="incidents")

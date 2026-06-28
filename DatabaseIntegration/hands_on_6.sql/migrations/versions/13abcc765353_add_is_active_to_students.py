"""add is_active to students

Revision ID: 13abcc765353
Revises: 7a03e55fe18d
Create Date: 2026-06-27
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "13abcc765353"
down_revision: Union[str, Sequence[str], None] = "7a03e55fe18d"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Add is_active column to students table."""
    op.add_column(
        "students",
        sa.Column(
            "is_active",
            sa.Boolean(),
            nullable=False,
            server_default=sa.true()
        )
    )


def downgrade() -> None:
    """Remove is_active column from students table."""
    op.drop_column("students", "is_active")
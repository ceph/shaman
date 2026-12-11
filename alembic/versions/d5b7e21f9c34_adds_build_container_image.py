"""Adds a Build.container_image field

Revision ID: d5b7e21f9c34
Revises: a1f3c9d2e4b5
Create Date: 2026-12-11 16:00:00.000000

"""

# revision identifiers, used by Alembic.
revision = 'd5b7e21f9c34'
down_revision = 'a1f3c9d2e4b5'
branch_labels = None
depends_on = None

from alembic import op
import sqlalchemy as sa


def upgrade():
    op.add_column('builds', sa.Column('container_image', sa.String(256), nullable=True))


def downgrade():
    op.drop_column('builds', 'container_image')

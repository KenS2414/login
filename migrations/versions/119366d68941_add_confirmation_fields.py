"""add confirmation fields

Revision ID: 119366d68941
Revises: 
Create Date: 2025-10-30 10:14:57.978673

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '119366d68941'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    """Initial schema: create users table with all fields (fresh installs)."""
    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('email', sa.String(length=255), nullable=False, unique=True),
        sa.Column('password_hash', sa.String(length=255), nullable=False),
        sa.Column('is_confirmed', sa.Boolean(), server_default=sa.text('0'), nullable=False),
        sa.Column('confirmed_at', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('(CURRENT_TIMESTAMP)'), nullable=False),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.text('(CURRENT_TIMESTAMP)'), nullable=False),
    )


def downgrade():
    op.drop_table('users')

"""add column to posts table 

Revision ID: 91d75acc2278
Revises: 837075f172c3
Create Date: 2026-01-07 23:22:53.998944

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '91d75acc2278'
down_revision: Union[str, Sequence[str], None] = '837075f172c3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None



def upgrade():
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade():
    op.drop_column('posts', 'content')
    pass
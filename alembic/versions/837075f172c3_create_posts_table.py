"""create posts table 

Revision ID: 837075f172c3
Revises: 9f006809b86e
Create Date: 2026-01-07 22:43:00.261560

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '837075f172c3'
down_revision = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.create_table('posts', sa.Column('id', sa.Integer(), nullable=False,
                    primary_key=True), sa.Column('title', sa.String(), nullable=False))
   

def downgrade():
    op.drop_table('posts')
   

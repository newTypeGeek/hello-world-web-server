# create a postgres sqlalchem orm for User Table
import datetime
import uuid

from sqlalchemy.types import DateTime, String, UUID
from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped


class PostgresBase(DeclarativeBase):
    pass


class UserOrm(PostgresBase):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime)
    updated_at: Mapped[datetime.datetime] = mapped_column(DateTime)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)

import datetime
import logging
import uuid

import psycopg2.errors
from sqlalchemy.exc import IntegrityError

import exceptions
from schemas.rests.user import UserDto, UserDtoResponse
from schemas.models.user import UserOrm

from stores.postgres import PostgresConnector


logger = logging.getLogger(__name__)


class User:
    def __init__(self):
        self._session_maker = PostgresConnector.get_session_maker()

    def create_user(self, user: UserDto) -> UserDtoResponse:

        with self._session_maker() as session:
            try:
                utc_now = self._get_utc_now()
                user_orm = UserOrm(
                    username=user.username, created_at=utc_now, updated_at=utc_now
                )
                session.add(user_orm)
                session.commit()
            except IntegrityError as e:
                session.rollback()
                if isinstance(e.orig, psycopg2.errors.UniqueViolation):
                    raise exceptions.UserAlreadyExists(
                        f"User {user.username} already exists"
                    ) from e
                raise
            except Exception as e:
                session.rollback()
                logger.exception("Error creating user: %s", e)
                raise

        return UserDtoResponse(
            id=user_orm.id,
            username=user_orm.username,
            created_at=self._localize_utc_datetime(user_orm.created_at),
            updated_at=self._localize_utc_datetime(user_orm.updated_at),
        )

    def list_users(self) -> list[UserDtoResponse]:
        with self._session_maker() as session:
            user_orms = session.query(UserOrm).all()
            return [
                UserDtoResponse(
                    id=user_orm.id,
                    username=user_orm.username,
                    created_at=self._localize_utc_datetime(user_orm.created_at),
                    updated_at=self._localize_utc_datetime(user_orm.updated_at),
                )
                for user_orm in user_orms
            ]

    def get_user(self, user_id: uuid.UUID) -> UserDtoResponse:
        with self._session_maker() as session:
            user_orm = session.query(UserOrm).filter(UserOrm.id == user_id).first()
            if not user_orm:
                raise exceptions.UserNotFound(f"User with id {user_id} not found")
            return UserDtoResponse(
                id=user_orm.id,
                username=user_orm.username,
                created_at=self._localize_utc_datetime(user_orm.created_at),
                updated_at=self._localize_utc_datetime(user_orm.updated_at),
            )

    def update_user(self, user_id: uuid.UUID, username: str) -> UserDtoResponse:
        with self._session_maker() as session:
            user_orm = session.query(UserOrm).filter(UserOrm.id == user_id).first()
            if not user_orm:
                raise exceptions.UserNotFound(f"User with id {user_id} not found")

            try:
                user_orm.username = username
                user_orm.updated_at = self._get_utc_now()
                session.commit()
            except IntegrityError as e:
                session.rollback()
                if isinstance(e.orig, psycopg2.errors.UniqueViolation):
                    raise exceptions.UserAlreadyExists(
                        f"User {username} already exists"
                    ) from e
                raise
            except Exception as e:
                session.rollback()
                logger.exception("Error updating user: %s", e)
                raise

            return UserDtoResponse(
                id=user_orm.id,
                username=user_orm.username,
                created_at=self._localize_utc_datetime(user_orm.created_at),
                updated_at=self._localize_utc_datetime(user_orm.updated_at),
            )

    def delete_user(self, user_id: uuid.UUID) -> None:
        with self._session_maker() as session:
            user_orm = session.query(UserOrm).filter(UserOrm.id == user_id).first()
            if not user_orm:
                return
            session.delete(user_orm)
            session.commit()

    def _get_utc_now(self) -> datetime.datetime:
        return datetime.datetime.now(datetime.timezone.utc)

    def _localize_utc_datetime(self, dt: datetime.datetime) -> datetime.datetime:
        if dt.tzinfo is None:
            return dt.replace(tzinfo=datetime.timezone.utc)
        return dt.astimezone(datetime.timezone.utc)

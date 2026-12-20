from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from backend.app.core.security.passwords import hash_password
from backend.app.models import Role, User, UserRole
from backend.app.schemas.auth.registration import RegisterRequest


class EmailAlreadyRegisteredError(Exception):
    pass


class RegistrationConfigurationError(Exception):
    pass


def register_customer(
    db: Session,
    registration: RegisterRequest,
) -> User:
    email = str(registration.email).strip().lower()

    try:
        existing_user = db.scalar(
            select(User).where(User.email == email)
        )

        if existing_user is not None:
            raise EmailAlreadyRegisteredError(
                "An account with this email already exists."
            )

        customer_role = db.scalar(
            select(Role).where(Role.name == "customer")
        )

        if customer_role is None:
            raise RegistrationConfigurationError(
                "The customer role is not configured."
            )

        user = User(
            email=email,
            full_name=registration.full_name,
            password_hash=hash_password(
                registration.password.get_secret_value()
            ),
            is_active=True,
            is_verified=False,
        )

        db.add(user)
        db.flush()

        db.add(
            UserRole(
                user_id=user.id,
                role_id=customer_role.id,
            )
        )

        db.commit()
        db.refresh(user)

        return user

    except (EmailAlreadyRegisteredError, RegistrationConfigurationError):
        db.rollback()
        raise

    except IntegrityError as exc:
        db.rollback()

        raise EmailAlreadyRegisteredError(
            "An account with this email already exists."
        ) from exc

    except Exception:
        db.rollback()
        raise

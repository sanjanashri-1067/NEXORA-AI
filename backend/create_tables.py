import sys

from app.db.database import Base, engine
from app.models.incident import Incident
from sqlalchemy.exc import SQLAlchemyError


def main() -> None:
    try:
        Base.metadata.create_all(bind=engine)
    except SQLAlchemyError as exc:
        print(f"Failed to create database tables: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc

    print(
        f"Database tables created successfully (including '{Incident.__tablename__}')."
    )


if __name__ == "__main__":
    main()

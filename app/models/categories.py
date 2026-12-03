from sqlalchemy.orm import Mapped, mapped_column

from .base import Base


class CategoriesORM(Base):
    __tablename__ = "categories"

    name: Mapped[str]
    # Keep the persisted legacy column until a real database migration removes it.
    completed: Mapped[bool] = mapped_column(default=False)

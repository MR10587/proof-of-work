from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .item import Item
    from .share import Share
    from .user import User


class List(Base):
    __tablename__ = "lists"

    id: Mapped[int] = mapped_column(primary_key=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))

    user: Mapped[User] = relationship("User", back_populates="lists")
    items: Mapped[list[Item]] = relationship(
        "Item",
        back_populates="list",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    shares: Mapped[list[Share]] = relationship(
        "Share",
        back_populates="list",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

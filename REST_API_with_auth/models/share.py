from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .list import List


class Share(Base):
    __tablename__ = "shares"
    __table_args__ = (
        CheckConstraint("role in ('editor', 'viewer')", name="user_role_check"),
        UniqueConstraint("list_id", "user_id", name="unique_user_list"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    list_id: Mapped[int] = mapped_column(ForeignKey("lists.id", ondelete="CASCADE"))
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    role: Mapped[str] = mapped_column(String(20))

    list: Mapped[List] = relationship("List", back_populates="shares")

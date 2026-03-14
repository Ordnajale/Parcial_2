from sqlalchemy import (
    String,
    Text,
    Boolean,
    Integer,
    ForeignKey,
    UniqueConstraint,
    Index,
    Table,
    Column,
    text
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.db import base


# =========================
# ASSOCIATION TABLE
# =========================

Tabla3 = Table(
    "product_posologies",
    base.metadata,
    Column(
        "product_id",
        Integer,
        ForeignKey("products.id", ondelete="CASCADE"),
        primary_key=True
    ),
    Column(
        "posology_id",
        Integer,
        ForeignKey("posologies.id", ondelete="RESTRICT"),
        primary_key=True
    ),
)


# =========================
# THERAPEUTIC GROUPS
# =========================

class Tabla1(base):
    __tablename__ = "tabla1"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    contraindications: Mapped[str | None] = mapped_column(Text)

    families: Mapped[list["Family"]] = relationship(
        back_populates="therapeutic_group",
        cascade="all, delete",
        passive_deletes=True
    )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "contraindications": self.contraindications
        }

class Tabla2(base):
    __tablename__ = "tabla2"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    contraindications: Mapped[str | None] = mapped_column(Text)

    families: Mapped[list["Family"]] = relationship(
        back_populates="therapeutic_group",
        cascade="all, delete",
        passive_deletes=True
    )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "contraindications": self.contraindications
        }





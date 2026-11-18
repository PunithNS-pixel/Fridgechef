"""Helper utilities for automatic ingredient provisioning and catalogue normalization."""

from decimal import Decimal
from sqlalchemy.orm import Session

from app.db.models.catalogue import Ingredient, ShelfLife


def ensure_ingredient(
    db: Session,
    raw_id_or_name: str,
    display_name: str | None = None,
    unit: str = "piece",
) -> Ingredient:
    """Ensure an ingredient exists in the catalogue.

    If not found, automatically creates the ingredient and default shelf life
    entries across all standard storage locations.
    """
    clean_id = (raw_id_or_name or "item").strip().lower().replace(" ", "_").replace("-", "_")
    clean_id = "".join(c for c in clean_id if c.isalnum() or c == "_")
    if not clean_id:
        clean_id = "custom_ingredient"

    ingredient = db.query(Ingredient).filter(Ingredient.id == clean_id).first()
    if not ingredient:
        name = display_name or clean_id.replace("_", " ").title()
        ingredient = Ingredient(
            id=clean_id,
            display_name=name,
            category="PRODUCE",
            default_unit=unit or "piece",
            price_inr_per_kg=Decimal("50.00"),
            aliases=[name.lower(), clean_id],
        )
        db.add(ingredient)
        db.flush()

        for storage, days in [("FRIDGE", 7), ("FREEZER", 30), ("PANTRY", 5), ("COUNTER", 3)]:
            db.add(
                ShelfLife(
                    ingredient_id=clean_id,
                    storage=storage,
                    days=days,
                    opened_days=days,
                )
            )
        db.flush()

    return ingredient


import json

from app.core.config import OUTPUT_DIR


def generate_bom(project_name, components):

    grouped_components = {}

    for component in components:

        key = (
            component.get("value"),
            component.get("footprint"),
            component.get("datasheet")
        )

        if key not in grouped_components:

            grouped_components[key] = {
                "reference": component["reference"],
                "references": [component["reference"]],
                "value": component.get("value"),
                "footprint": component.get("footprint"),
                "quantity": 1,
                "datasheet": component.get("datasheet")
            }

        else:

            item = grouped_components[key]

            item["references"].append(
                component["reference"]
            )

            item["reference"] = ", ".join(
                item["references"]
            )

            item["quantity"] += 1

    bom_components = list(
        grouped_components.values()
    )

    bom_data = {
        "project_name": project_name,
        "total_unique_parts": len(bom_components),
        "total_components": len(components),
        "components": bom_components
    }

    output_file = OUTPUT_DIR / "bom.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(
            bom_data,
            file,
            indent=4
        )

    return bom_data

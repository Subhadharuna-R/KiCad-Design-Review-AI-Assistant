
def check_missing_values(components):

    issues = []

    for component in components:

        if not component.get("value"):

            issues.append({
                "type": "missing_value",
                "component": component["reference"],
                "severity": "warning",
                "message": "Component has no value"
            })

    return issues


def check_missing_footprints(components):

    issues = []

    for component in components:

        if not component.get("footprint"):

            issues.append({
                "type": "missing_footprint",
                "component": component["reference"],
                "severity": "warning",
                "message": "Component has no footprint"
            })

    return issues


def check_single_pin_nets(nets):

    issues = []

    for net in nets:

        connections = net.get("connections", [])

        if len(connections) == 1:

            issues.append({
                "type": "single_pin_net",
                "net": net["net_name"],
                "severity": "warning",
                "message": "Net has only one connected pin",
                "connections": connections
            })

    return issues


def check_inconsistent_footprints(components):

    issues = []

    value_groups = {}

    for component in components:

        value = component.get("value")
        footprint = component.get("footprint")

        if value:

            value_groups.setdefault(value, []).append(
                component
            )

    for value, group in value_groups.items():

        footprints = {
            item.get("footprint")
            for item in group
        }

        if len(group) > 1 and len(footprints) > 1:

            issues.append({
                "type": "inconsistent_footprint",
                "value": value,
                "severity": "warning",
                "components": [
                    item["reference"] for item in group
                ],
                "footprints": list(footprints),
                "message": (
                    "Components with the same value "
                    "have different footprints"
                )
            })

    return issues


def check_decoupling_capacitors(components, nets):

    issues = []

    # Common power-net naming patterns
    power_names = (
        "vcc", "vdd", "3v3", "5v", "vin", "power"
    )

    ground_names = ("gnd", "ground")

    capacitors = []

    for component in components:

        value = (component.get("value") or "").lower()

        if value.endswith("f") and any(
            unit in value for unit in ("nf", "uf", "pf")
        ):
            capacitors.append(component["reference"])

    # Identify components connected to power nets
    for net in nets:

        net_name = (net.get("net_name") or "").lower()

        if not any(name in net_name for name in power_names):
            continue

        for connection in net.get("connections", []):

            reference = connection["component"]

            if reference.startswith("U"):

                if not capacitors:

                    issues.append({
                        "type": "possible_missing_decoupling",
                        "component": reference,
                        "net": net["net_name"],
                        "severity": "review_required",
                        "message": (
                            "Review whether this IC requires "
                            "a decoupling capacitor."
                        )
                    })

    return issues


def run_design_checks(components, nets):

    issues = []

    issues.extend(check_missing_values(components))

    issues.extend(check_missing_footprints(components))

    issues.extend(check_single_pin_nets(nets))

    issues.extend(check_inconsistent_footprints(components))

    issues.extend(
        check_decoupling_capacitors(components, nets)
    )

    return issues

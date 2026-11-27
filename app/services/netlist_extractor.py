
import json

from app.core.config import OUTPUT_DIR


def extract_netlist(nets):

    netlist_data = {
        "total_nets": len(nets),
        "nets": nets
    }

    output_file = OUTPUT_DIR / "netlist.json"

    with open(output_file, "w", encoding="utf-8") as file:

        json.dump(
            netlist_data,
            file,
            indent=4
        )

    return netlist_data


def find_components_by_net(nets, net_name):

    for net in nets:

        if net["net_name"].lower() == net_name.lower():

            return net["connections"]

    return []

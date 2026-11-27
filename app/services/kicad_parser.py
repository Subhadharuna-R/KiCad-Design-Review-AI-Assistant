
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

from app.core.config import KICAD_CLI


def export_netlist(schematic_path, output_path):

    command = [
        KICAD_CLI,
        "sch",
        "export",
        "netlist",
        "--format",
        "kicadxml",
        "-o",
        str(output_path),
        str(schematic_path)
    ]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=60
        )

        if result.returncode != 0:
            raise RuntimeError(
                f"KiCad CLI error: {result.stderr}"
            )

        if not output_path.exists():
            raise RuntimeError("Netlist XML was not generated")

    except FileNotFoundError:
        raise RuntimeError(
            "KiCad CLI not found. Install KiCad and configure "
            "the KICAD_CLI environment variable if necessary."
        )

    except subprocess.TimeoutExpired:
        raise RuntimeError("KiCad CLI execution timed out")


def parse_kicad_xml(xml_path):

    tree = ET.parse(xml_path)
    root = tree.getroot()

    components = []
    nets = []

    # Extract components
    for comp in root.findall(".//components/comp"):

        reference = comp.get("ref")

        value = comp.findtext("value")
        footprint = comp.findtext("footprint")
        datasheet = comp.findtext("datasheet")

        components.append({
            "reference": reference,
            "value": value or None,
            "footprint": footprint or None,
            "datasheet": datasheet or None
        })

    # Extract net connections
    for net in root.findall(".//nets/net"):

        net_name = net.get("name")
        connections = []

        for node in net.findall("node"):

            connections.append({
                "component": node.get("ref"),
                "pin": node.get("pin"),
                "pin_name": node.get("pinfunction")
            })

        nets.append({
            "net_name": net_name,
            "connections": connections
        })

    return {
        "components": components,
        "nets": nets
    }


def process_schematic(schematic_path):

    schematic_path = Path(schematic_path)

    xml_path = schematic_path.parent / "netlist.xml"

    export_netlist(schematic_path, xml_path)

    design_data = parse_kicad_xml(xml_path)

    return design_data

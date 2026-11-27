
import shutil
import zipfile
from pathlib import Path

from app.core.config import UPLOAD_DIR, MAX_UPLOAD_SIZE


def extract_kicad_project(zip_file):

    # Read uploaded file
    file_content = zip_file.file.read()

    if len(file_content) > MAX_UPLOAD_SIZE:
        raise ValueError("Uploaded ZIP exceeds the 50 MB limit")

    if not zipfile.is_zipfile(
        __import__("io").BytesIO(file_content)
    ):
        raise ValueError("Please upload a valid ZIP file")

    project_dir = UPLOAD_DIR / "active_project"

    # Remove previous project
    if project_dir.exists():
        shutil.rmtree(project_dir)

    project_dir.mkdir(parents=True)

    import io

    with zipfile.ZipFile(io.BytesIO(file_content)) as archive:

        total_size = sum(item.file_size for item in archive.infolist())

        if total_size > 200 * 1024 * 1024:
            raise ValueError("Extracted project is too large")

        for item in archive.infolist():

            if item.is_dir():
                continue

            member_path = Path(item.filename)

            if member_path.is_absolute() or ".." in member_path.parts:
                raise ValueError("Unsafe ZIP file path detected")

            if item.file_size > 50 * 1024 * 1024:
                raise ValueError("Individual file is too large")

            if member_path.suffix.lower() not in {
                ".kicad_sch",
                ".kicad_pcb",
                ".kicad_pro",
                ".kicad_prl",
                ".kicad_wks",
                ".kicad_dru",
                ".kicad_sym",
                ".kicad_mod",
                ".kicad_table",
                ".kicad_fp",
                ".kicad",
                ".json",
                ".txt",
                ".lib",
                ".pretty",
                ".svg",
                ".step",
                ".wrl"
            } and member_path.name not in {
                "fp-lib-table",
                "sym-lib-table"
            }:
                continue

            destination = project_dir / member_path

            resolved_destination = destination.resolve()

            if not resolved_destination.is_relative_to(
                project_dir.resolve()
            ):
                raise ValueError("Unsafe extraction path")

            destination.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            with archive.open(item) as source:
                with open(destination, "wb") as target:
                    shutil.copyfileobj(source, target)

    schematic_files = list(
        project_dir.rglob("*.kicad_sch")
    )

    if not schematic_files:
        raise ValueError(
            "No KiCad schematic (.kicad_sch) found"
        )

    if len(schematic_files) > 1:
        raise ValueError(
            "Multiple schematics found. This beginner version "
            "supports one schematic per project."
        )

    return project_dir, schematic_files[0]

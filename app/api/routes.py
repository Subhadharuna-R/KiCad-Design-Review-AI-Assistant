
import json

from fastapi import APIRouter, UploadFile, File, HTTPException, Request

from app.models.schemas import (
    AskRequest,
    AskResponse
)

from app.utils.file_handler import extract_kicad_project

from app.services.kicad_parser import process_schematic
from app.services.bom_generator import generate_bom
from app.services.netlist_extractor import extract_netlist
from app.services.rule_engine import run_design_checks
from app.services.llm_service import generate_ai_review
from app.services.question_service import answer_question

from app.core.config import OUTPUT_DIR


router = APIRouter()


@router.post("/upload")
def upload_project(
    request: Request,
    file: UploadFile = File(...)
):

    try:

        if not file.filename.lower().endswith(".zip"):
            raise HTTPException(
                status_code=400,
                detail="Please upload a ZIP file"
            )

        project_dir, schematic_path = extract_kicad_project(
            file
        )

        # Extract design information
        design_data = process_schematic(schematic_path)

        components = design_data["components"]
        nets = design_data["nets"]

        project_name = schematic_path.stem

        # Generate BOM
        bom = generate_bom(
            project_name,
            components
        )

        # Extract netlist
        netlist = extract_netlist(nets)

        # Run Python design checks
        issues = run_design_checks(
            components,
            nets
        )

        # Generate AI review
        ai_review = generate_ai_review(
            project_name,
            bom,
            netlist,
            issues
        )

        review = {
            "project_name": project_name,
            "issues": issues,
            "ai_review": ai_review
        }

        # Save review output
        with open(
            OUTPUT_DIR / "review.json",
            "w",
            encoding="utf-8"
        ) as output_file:

            json.dump(
                review,
                output_file,
                indent=4
            )

        # Store active project information
        request.app.state.bom = bom
        request.app.state.netlist = netlist
        request.app.state.review = review

        return {
            "message": "KiCad project processed successfully",
            "project_name": project_name,
            "total_components": bom["total_components"],
            "total_unique_parts": bom["total_unique_parts"],
            "total_nets": netlist["total_nets"],
            "outputs": [
                "bom.json",
                "netlist.json",
                "review.json"
            ]
        }

    except HTTPException:
        raise

    except (ValueError, RuntimeError) as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Project processing failed: {error}"
        )


@router.get("/bom")
def get_bom(request: Request):

    bom = getattr(
        request.app.state,
        "bom",
        None
    )

    if bom is None:

        raise HTTPException(
            status_code=404,
            detail="Please upload a KiCad project first"
        )

    return bom


@router.get("/review")
def get_review(request: Request):

    review = getattr(
        request.app.state,
        "review",
        None
    )

    if review is None:

        raise HTTPException(
            status_code=404,
            detail="Please upload a KiCad project first"
        )

    return review


@router.post("/ask", response_model=AskResponse)
def ask_question(
    data: AskRequest,
    request: Request
):

    bom = getattr(
        request.app.state,
        "bom",
        None
    )

    netlist = getattr(
        request.app.state,
        "netlist",
        None
    )

    if bom is None or netlist is None:

        raise HTTPException(
            status_code=404,
            detail="Please upload a KiCad project first"
        )

    try:

        answer = answer_question(
            data.question,
            bom,
            netlist
        )

        return {
            "question": data.question,
            "answer": answer
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Question processing failed: {error}"
        )

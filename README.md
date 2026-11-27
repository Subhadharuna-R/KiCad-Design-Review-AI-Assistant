
# KiCad AI Design Assistant

## 1. Project Overview

KiCad AI Design Assistant is a Python-based tool
that analyzes electronic designs created using KiCad.

It extracts component information, generates a
Bill of Materials (BOM), analyzes electrical
connections and uses an LLM to provide design
reviews and answer user questions.

## 2. Features

- Upload KiCad projects using ZIP files.
- Extract schematic information.
- Generate structured BOM JSON.
- Extract electrical net connections.
- Perform Python-based design checks.
- Generate AI-powered design reviews.
- Answer questions about components and nets.
- REST API using FastAPI.
- Unit testing using Pytest.

## 3. Technologies Used

- Python 3.11
- KiCad 9.x
- FastAPI
- Groq LLM
- XML ElementTree
- Pydantic
- Pytest

## 4. Architecture

The application follows a modular architecture.

1. User uploads a KiCad ZIP project.
2. File handler extracts the project.
3. KiCad CLI exports the schematic as XML.
4. Python parses the XML.
5. BOM and netlist are generated.
6. Rule engine identifies potential issues.
7. Groq LLM explains the findings.
8. FastAPI returns the results.

## 5. KiCad Parsing Approach

This project uses KiCad CLI instead of manually
parsing the schematic S-expression format.

The command exports the schematic netlist into
KiCad XML format.

Python's ElementTree library extracts the
component and net information.

## 6. Installation

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

Navigate to the project:

cd kicad-ai-assistant

Create a virtual environment:

python -m venv .venv

Activate it on Windows:

.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Install KiCad and ensure kicad-cli is accessible.

## 7. Environment Configuration

Create a .env file in the project root.

Add:

GROQ_API_KEY=your_api_key
GROQ_MODEL=your_supported_model_name

Never commit the actual API key.

## 8. Run the Application

uvicorn app.main:app --reload

Open:

http://localhost:8000/docs

## 9. API Endpoints

POST /upload

Upload a zipped KiCad project.

GET /bom

Retrieve the generated BOM.

GET /review

Retrieve the AI design review.

POST /ask

Ask questions about the electronic design.

Example:

{
    "question": "Which components are connected to 3V3?"
}

## 10. Sample Outputs

The outputs directory contains:

- bom.json
- netlist.json
- review.json

## 11. Testing

Run:

pytest -v

## 12. Design Choices

- KiCad CLI provides structured schematic exports.
- ElementTree simplifies XML processing.
- Python handles deterministic design checks.
- Groq provides natural-language explanations.
- FastAPI exposes the application through REST APIs.

## 13. Known Limitations

- Supports one schematic per uploaded project.
- Requires KiCad CLI to be installed.
- Uses one active project at a time.
- Decoupling checks are preliminary heuristics.
- ERC and full electrical validation are not
  implemented in this initial version.
- PCB layout validation is not implemented.
- LLM responses depend on the supplied design data.

## 14. Future Enhancements

- PCB design analysis.
- KiCad Action Plugin.
- Gerber export.
- Schematic PDF export.
- Advanced rule-based validation.
- Agent-based question routing.

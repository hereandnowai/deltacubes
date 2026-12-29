# Delta Cubes Training Materials

Training program materials in two sub-projects. `project-1-applied-ai` has a client brief for an applied LLM fine-tuning program and a curriculum workbook for applied AI in engineering. `project-2-moveworks` has a training proposal for the Moveworks platform, prepared for Delta Cubes.

## Contents

- `project-1-applied-ai/`
  - `Applied_LLM_Fine_Tuning_Client_Requirement_Brief.docx` – Requirements for a hands-on LLM fine-tuning program: dataset design, LoRA fine-tuning, evaluation, deployment and demo expectations.
  - `Applied_AI_for_Engineering_Curriculum- update with duration.xlsx` – Curriculum workbook with four sheets: Metadata, Core Curriculum, Advanced Tracks and For Senior Managers&Leadership.
  - `read_xlsx.py` – Script that reads the workbook with pandas and prints sheet names, sizes and previews as JSON.
  - `requirements.txt` – Python dependencies: pandas and openpyxl.
- `project-2-moveworks/`
  - `Delta_Cubes_Moveworks_Training_Proposal.md`, `.docx` and `.pdf` – 60-hour online training proposal for the Moveworks platform (40 hours intermediate, 20 hours advanced), in three formats.
  - `WhatsApp Image 2026-03-27 at 00.21.24.jpeg` – Image file, not reviewed.

## Getting started

Run the spreadsheet reader from the `project-1-applied-ai` folder:

```bash
cd project-1-applied-ai
pip install -r requirements.txt
python3 read_xlsx.py
```

The script installs pandas and openpyxl with pip if pandas is missing.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

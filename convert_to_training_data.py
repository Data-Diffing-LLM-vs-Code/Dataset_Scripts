import json
from pathlib import Path

cases_dir = Path("samples/postprocessing/accepted_cases")
output_path = Path("samples/final_training_data/training.jsonl")

system_prompt = "Compare the following two XML documents and return a JSON array of changes."

with output_path.open("w", encoding="utf-8") as output:
    for case in sorted(cases_dir.iterdir()):
        if not case.is_dir():
            continue

        case_id = case.name
        xml_a = case / f"{case_id}_a.xml"
        xml_b = case / f"{case_id}_b.xml"
        changes_file = case / f"{case_id}_changes.json"

        changes = json.loads(changes_file.read_text(encoding="utf-8"))
        if not isinstance(changes, list):
            raise ValueError(f"Expected a JSON array in {changes_file}")

        record = {
            "messages": [
                {"role": "system", "content": system_prompt},
                {
                    "role": "user",
                    "content": (
                        "Compare these XML documents.\n"
                        "XML A:\n"
                        f"{xml_a.read_text(encoding='utf-8')}\n"
                        "\n\n"
                        "XML B:\n"
                        f"{xml_b.read_text(encoding='utf-8')}\n"
                    ),
                },
                {
                    "role": "assistant",
                    "content": json.dumps(changes, ensure_ascii=False),
                },
            ]
        }
        output.write(json.dumps(record, ensure_ascii=False) + "\n")
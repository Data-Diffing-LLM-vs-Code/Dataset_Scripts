import json
import re
from pathlib import Path

cases_folder = Path("samples/postprocessing/cases")
accepted_folder = Path("samples/postprocessing/accepted_cases")
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
RESET = "\033[0m"

def flag_potential_errors():
    cases = list(cases_folder.iterdir())
    cases.sort()

    for case in cases:
        changes_file = Path(case / Path(case.stem + "_changes.json"))
        changes_content = changes_file.read_text()
        changes = json.loads(changes_content)

        if bool(re.search("xmlns", changes_content)):
            case.replace(Path(str(case) + "_n"))
            case=Path(str(case) + "_n")

        for change in changes:
            if change["oldValue"] == change["newValue"]:
                case.replace(Path(str(case) + f"_d_{change['line']}"))
                case = Path(str(case) + f"_d_{change['line']}")

def remove_changes_with_same_old_and_new_value():
    cases = list(cases_folder.iterdir())
    cases.sort()
    for case in cases:
        changes_file = Path(case / Path(case.stem + "_changes.json"))
        changes_content = changes_file.read_text()
        changes = json.loads(changes_content)

        for change in changes:
            if change["oldValue"] == change["newValue"]:
                print(f"Removing duplicate at {YELLOW}{case.stem}{RESET}: {change['line']} - {change['oldValue']}")
                changes.remove(change)

        changes_file.write_text(json.dumps(changes, indent=2))

def find_namespace_leftovers():
    cases = list(accepted_folder.iterdir())
    cases.sort()
    for case in cases:
        changes_file = Path(case / Path(case.stem + "_changes.json"))
        changes_content = changes_file.read_text()

        if bool(re.search("http", changes_content)):
            case.replace(case + "_n")

if __name__ == "__main__":
    #flag_potential_errors()
    remove_changes_with_same_old_and_new_value()
    #find_namespace_leftovers()
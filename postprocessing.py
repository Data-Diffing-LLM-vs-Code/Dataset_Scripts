import json
import re
from pathlib import Path

source = Path("samples/postprocessing/source")
cases = Path("samples/postprocessing/cases")
accepted_cases = Path("samples/postprocessing/accepted_cases")
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
RESET = "\033[0m"

def move_files():
    files = list(source.iterdir())
    files.sort()
    for file in files:
        if "_b" in file.stem or "statistics" in file.stem or "changes" in file.stem:
            continue

        print(f"{RED}Current Case: {file.stem.replace("_a", "")}{RESET}")

        case_dir = Path(cases / file.stem.replace("_a", ""))
        case_dir.mkdir(exist_ok=True)

        file_b= Path(str(file).replace("_a", "_b"))
        changes_file = Path(source / Path("changes_" + str(file.stem).replace("_a", "") + ".json"))
        statistics_file = Path(source / Path("statistics_" + str(file.stem).replace("_a", "") + ".json"))

        print(file)
        print(file_b)
        print(changes_file)
        print(statistics_file)

        file.replace(case_dir / file.name)
        file_b.replace(case_dir / file_b.name)
        changes_file.replace(case_dir / changes_file.name)
        statistics_file.replace(case_dir / statistics_file.name)

def flag_potential_errors():
    files = list(cases.iterdir())
    files.sort()
    for file in files:
        changes_file = Path(file / Path("changes_" + str(file.stem) + ".json"))
        changes_content = changes_file.read_text()
        changes = json.loads(changes_content)

        if bool(re.search("xmlns", changes_content)):
            file.replace(Path(file.parent / Path(file.stem + "_n")))
            file=Path(file.parent / Path(file.stem + "_n"))

        for change in changes:
            if change["oldValue"] == change["newValue"]:
                print(f"Duplicate at {YELLOW}{file.stem}{RESET}: {change['line']} - {change['oldValue']}")

def remove_changes_with_same_old_and_new_value():
    files = list(accepted_cases.iterdir())
    files.sort()
    for file in files:
        changes_file = Path(file / Path("changes_" + str(file.stem.replace("_n","")) + ".json"))
        changes_content = changes_file.read_text()
        changes = json.loads(changes_content)

        for change in changes:
            if change["oldValue"] == change["newValue"]:
                print(f"Removing duplicate at {YELLOW}{file.stem}{RESET}: {change['line']} - {change['oldValue']}")
                changes.remove(change)

        changes_file.write_text(json.dumps(changes, indent=2))

def find_namespace_leftovers():
    files = list(accepted_cases.iterdir())
    files.sort()
    for file in files:
        changes_file = Path(file / Path("changes_" + str(file.stem) + ".json"))
        changes_content = changes_file.read_text()

        if bool(re.search("http", changes_content)):
            print(f"Namespace leftover at {file}")

if __name__ == "__main__":
    # move_files()
    #flag_potential_errors()
    #remove_changes_with_same_old_and_new_value()
    find_namespace_leftovers()
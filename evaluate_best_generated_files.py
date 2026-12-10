import json
from pathlib import Path

source_folder = Path("samples/evaluation/source")
removing_folder = Path("samples/evaluation/removing/")
accepted_folder = Path("samples/evaluation/accepted/")
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
RESET = "\033[0m"

cases = list(source_folder.iterdir())
cases.sort()
i = 0
for case in cases:

    print(f"{RED}Current case: {case.stem}{RESET}")
    changes_file = case / Path(case.stem + "_changes.json")
    changes_parsed = json.loads(changes_file.read_text())
    statistics_file = case / Path(case.stem + "_statistics.json")
    statistics_parsed = json.loads(statistics_file.read_text())

    # check if enough changes were made (i took the threshold as 5% of the number of total lines of the original file)
    file_line_count = len(Path(case / Path(case.stem + "_a.xml")).read_text().splitlines())
    nr_of_changes = len(changes_parsed)

    if nr_of_changes < 0.05 * file_line_count:
        print(
            f"{YELLOW}Not enough changes were made: {nr_of_changes} changes for {file_line_count} lines{RESET}")
        i += 1

        case.replace(removing_folder / case.stem)
    else:
        case.replace(accepted_folder / case.stem)

print(f"{i} from {len(cases)} files were not accepted")

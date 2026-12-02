import json
from pathlib import Path

changes_folder = Path("samples/evaluation/source/changes")
samples_folder = Path("samples/evaluation/source/samples")
statistics_folder = Path("samples/evaluation/source/statistics")
removing_folder = "samples/evaluation/removing/"
accepted_folder = "samples/evaluation/accepted/"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
RESET = "\033[0m"

files = list(samples_folder.iterdir())
files.sort()
i = 0
for file in files:
    if "_b" in file.stem:
        continue

    print(f"{RED}Current File: {file.stem}{RESET}")
    changes_file = changes_folder / Path("changes_" + file.stem.replace("_a", "").replace("_b", "") + ".json")
    print(f"Corresponding changes file: {changes_file}")
    changes_parsed = json.loads(changes_file.read_text())
    statistics_file = statistics_folder / Path("statistics_" + file.stem.replace("_a", "").replace("_b", "") + ".json")
    print(f"Corresponding statistics file: {statistics_file}")
    statistics_parsed = json.loads(statistics_file.read_text())

    print(changes_parsed[0] if len(changes_parsed) > 0 else "No changes found")

    to_remove = False
    # if any operations failed
    if statistics_parsed.get("element_removal_failed") + statistics_parsed.get(
            "element_renaming_failed") + statistics_parsed.get("element_adding_failed") + statistics_parsed.get(
        "attribute_removal_failed") + statistics_parsed.get("attribute_adding_failed") + statistics_parsed.get(
        "attribute_renaming_failed") + statistics_parsed.get(
        "attribute_value_changing_failed") + statistics_parsed.get("text_changing_failed") > 0:
        print(f"{YELLOW}Some operations failed{RESET}")
        i += 1
        to_remove = True

    # check if enough changes were made (i took the threshold as 5% of the number of total lines of the original file)
    original_file_line_count = len(file.read_text().splitlines())
    nr_of_changes = len(changes_parsed)

    if nr_of_changes < 0.05 * original_file_line_count and to_remove == False:
        print(
            f"{YELLOW}Not enough changes were made: {nr_of_changes} changes for {original_file_line_count} lines{RESET}")
        i += 1
        to_remove = True

    # check file length
    if original_file_line_count < 50 and to_remove == False:
        print(f"{YELLOW}File is too small: {original_file_line_count} lines{RESET}")
        i += 1
        to_remove = True

    file_b = Path(str(file).replace("_a", "_b"))
    if to_remove == True:
        file_b.replace(removing_folder + file_b.name)
        file.replace(removing_folder + file.name)
        changes_file.replace(removing_folder + changes_file.name)
        statistics_file.replace(removing_folder + statistics_file.name)
    else:
        file.replace(accepted_folder + file.name)
        file_b.replace(accepted_folder + file_b.name)
        changes_file.replace(accepted_folder + changes_file.name)
        statistics_file.replace(accepted_folder + statistics_file.name)

print(f"{i} from {len(files)} files were not accepted")

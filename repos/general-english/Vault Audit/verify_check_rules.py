"""Run the six disposable acceptance cases for Check Rules v1."""

import argparse
import copy
import json
import re
import tempfile
from pathlib import Path


EXAMPLE = Path(__file__).with_name("Example Evidence.json")
REFERENCE_A = "references/Reference A.txt"
REFERENCE_MIRROR = "references/Reference A mirror.txt"
REFERENCE_B = "references/Reference B.txt"
NOTE = "vault/Box plurals.md"
STUDENT = "course/FX-01 Student.md"
KEY = "course/FX-01 Teacher Key.md"
PLURAL = re.compile(r'\bplural of "([^"]+)" is "([^"]+)"\.', re.IGNORECASE)


def read(root, path):
    return (root / path).read_text(encoding="utf-8")


def line(text, index):
    # The example locators are 1-based.
    return text.splitlines()[index - 1]


def check_coverage(root, inventory):
    observed = {path.relative_to(root).as_posix() for path in root.rglob("*") if path.is_file()}
    registered = set(inventory)
    if observed != registered:
        difference = sorted(observed ^ registered)
        return "FILE_INVENTORY_MISMATCH", f"File listing and register differ for {difference}."

    failures = []
    total_pages = 0
    for path, record in inventory.items():
        if path.startswith("references/"):
            # Each form-feed separates two original pages in these fictional sources.
            pages = list(range(1, read(root, path).count("\f") + 2))
            total_pages += len(pages)
            if record.get("pages") != pages:
                failures.append(f"{path} has original pages {pages}. Inventory pages {record.get('pages')}.")
    if failures:
        return "PAGE_INVENTORY_MISMATCH", " ".join(failures)
    return "PASS", f"All {len(observed)} files and all {total_pages} physical pages are listed."


def check_heading(root, link):
    origin = line(read(root, link["path"]), link["line"])
    match = re.fullmatch(r"\[\[([^#\]]+)#([^\]]+)\]\]", origin)
    if not match:
        return "LINK_UNREADABLE", f"{link['path']} line {link['line']} gives {origin!r}."
    stem, heading = match.groups()
    targets = list(root.rglob(f"{stem}.md"))
    if len(targets) != 1:
        return "LINK_TARGET_UNRESOLVED", f"{origin} resolves to {len(targets)} files."
    headings = re.findall(r"^#{1,6} +(.+)$", targets[0].read_text(encoding="utf-8"), re.MULTILINE)
    if heading not in headings:
        return "HEADING_NOT_FOUND", f"{origin} resolves to a file with headings {headings}."
    return "PASS", f"{origin} resolves to the heading {heading!r}."


def check_claim(root, claim, catalogue):
    occurrence = claim["occurrence"]
    original = line(read(root, occurrence["path"]), occurrence["line"])
    proposition = PLURAL.search(claim["text"])
    if original != claim["text"] or not proposition:
        return "CLAIM_UNRESOLVED", f"Claim and occurrence give {claim['text']!r} and {original!r}."
    noun, claimed_plural = proposition.groups()
    by_work = set()
    by_author = set()
    by_bytes = set()
    passages = []
    contradictions = []
    for citation in claim["citations"]:
        path = citation["path"]
        source = read(root, path)
        page = source.split("\f")[citation["page"] - 1]
        passage = line(page, citation["line_on_page"])
        details = catalogue[path]
        passages.append(f"{path}, page {citation['page']}, work {details['work_id']}: {passage}")
        actual = PLURAL.search(passage)
        if actual is None or actual.group(1) != noun:
            continue
        if actual.group(2) != claimed_plural:
            contradictions.append(path)
            continue
        by_work.add(details["work_id"])
        by_author.add(details["author"])
        by_bytes.add((root / path).read_bytes())
    evidence = "\n".join(passages)
    if contradictions:
        return "CLAIM_CONTRADICTED", evidence
    independent_count = min(len(by_work), len(by_author), len(by_bytes))
    if independent_count < 2:
        return "INDEPENDENT_AUTHORITY_MISSING", f"{independent_count} independent work(s).\n{evidence}"
    return "PASS", f"{independent_count} independent works support {claim['id']}.\n{evidence}"


def check_assessment(root, relationship, claim):
    noun, plural = PLURAL.search(claim["text"]).groups()
    version, item = relationship["form_version"], relationship["item"]
    student_ref, key_ref = relationship["student"], relationship["key"]
    student_paper = read(root, student_ref["path"])
    teacher_key = read(root, key_ref["path"])
    prompt = line(student_paper, student_ref["line"])
    answer = line(teacher_key, key_ref["line"])
    evidence = f"Student {prompt}\nKey {answer}"
    if relationship["label"] != "assessed in":
        return "ASSESSMENT_TEST_INPUT_INVALID", evidence
    if line(student_paper, 1) != f"# {version} Student Version" or line(teacher_key, 1) != f"# {version} Teacher Key":
        return "FORM_VERSION_MISMATCH", evidence
    if f'{item}. Write the plural of "{noun}".' not in prompt or not answer.startswith(f'{item}. "{plural}" '):
        return "TARGET_NOT_MATCHED_TO_ITEM", evidence
    student_marks = re.search(r"\((\d+) points?\)$", prompt)
    key_marks = re.search(r"\((\d+) points?\)$", answer)
    if not student_marks or not key_marks or key_marks.group(1) == "0":
        return "NO_SCORED_TARGET", evidence
    if student_marks.group(1) != key_marks.group(1):
        return "MARKS_MISMATCH", evidence
    return "PASS", evidence


def evaluate(root, dataset):
    return {
        "coverage": check_coverage(root, dataset["inventory"]),
        "heading": check_heading(root, dataset["link"]),
        "claim": check_claim(root, dataset["claim"], dataset["source_catalogue"]),
        "assessment": check_assessment(root, dataset["relationship"], dataset["claim"]),
    }


def run_case(example, case):
    dataset = copy.deepcopy(example)
    originals = dataset.pop("originals")
    if case == "Broken heading":
        originals[NOTE] = originals[NOTE].replace("#Plural item", "#Singular item")
    elif case == "Omitted page":
        dataset["inventory"][REFERENCE_A]["pages"].remove(2)
    elif case == "Duplicate authority":
        dataset["claim"]["citations"][1].update(path=REFERENCE_MIRROR, printed_page="5")
    elif case == "Contradictory citation":
        originals[REFERENCE_B] = originals[REFERENCE_B].replace('"boxes"', '"boxs"')
    elif case == "False assessment label":
        for path in (STUDENT, KEY):
            originals[path] = originals[path].replace("(1 point)", "(0 points)")

    with tempfile.TemporaryDirectory(prefix="vault-rules-fixture-") as folder:
        root = Path(folder)
        for path, content in originals.items():
            target = root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8", newline="\n")
        return evaluate(root, dataset)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show-evidence", action="store_true", help="Print source and check details for each case.")
    options = parser.parse_args()
    example = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    cases = {
        "Valid example": {},
        "Broken heading": {"heading": "HEADING_NOT_FOUND"},
        "Omitted page": {"coverage": "PAGE_INVENTORY_MISMATCH"},
        "Duplicate authority": {"claim": "INDEPENDENT_AUTHORITY_MISSING"},
        "Contradictory citation": {"claim": "CLAIM_CONTRADICTED"},
        "False assessment label": {"assessment": "NO_SCORED_TARGET"},
    }
    passed = 0
    for name, expected in cases.items():
        results = run_case(example, name)
        failures = {check: code for check, (code, _) in results.items() if code != "PASS"}
        correct = failures == expected
        passed += correct
        detail = ", ".join(failures.values()) or "all four checks accepted"
        print(f"{'PASS' if correct else 'FAIL'} | {name} | {detail}")
        if not correct:
            print(f"  Expected only {expected}. Found {failures}.")
        if options.show_evidence:
            for check, (code, evidence) in results.items():
                print(f"  {check} | {code}\n    {evidence.replace(chr(10), chr(10) + '    ')}")
    print(f"{passed}/{len(cases)} cases matched the expected outcome.")
    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    raise SystemExit(main())

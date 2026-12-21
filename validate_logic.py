import csv

def evaluate(row):
    fields = ("reset", "enable", "input_a", "input_b")
    values = []

    for field in fields:
        value = row.get(field, "")
        if value is None or str(value).strip() == "":
            return "INVALID"
        try:
            number = int(value)
        except ValueError:
            return "INVALID"
        if number not in (0, 1):
            return "INVALID"
        values.append(number)

    reset, enable, input_a, input_b = values
    return int((not reset) and enable and input_a and input_b)


with open("practice-data.csv", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    print("case_id expected_output observed_output result")
    for row in reader:
        observed = evaluate(row)
        expected = int(row["expected_output"])
        result = "PASS" if observed == expected else "FAIL"
        print(row["case_id"], expected, observed, result)

print("\nAdditional validation cases:")
cases = [
    ("V01 normal", {"reset": "0", "enable": "1", "input_a": "1", "input_b": "1"}, 1),
    ("V02 missing input", {"reset": "0", "enable": "1", "input_a": "", "input_b": "1"}, "INVALID"),
    ("V03 constraint violation", {"reset": "0", "enable": "1", "input_a": "2", "input_b": "1"}, "INVALID"),
]
for name, row, expected in cases:
    observed = evaluate(row)
    result = "PASS" if observed == expected else "FAIL"
    print(name, "expected =", expected, "observed =", observed, result)

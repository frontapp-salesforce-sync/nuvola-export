import csv

from contacts_export import clean_contact, run_export


def write_upload(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "email", "city", "country"])
        writer.writeheader()
        writer.writerows(rows)


def read_export(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def test_clean_contact_normalises_fields():
    contact = {"name": "  Anna   Rossi ", "email": " Anna.Rossi@Example.com ", "city": " Milano ", "country": "it"}
    assert clean_contact(contact) == {
        "name": "Anna Rossi",
        "email": "anna.rossi@example.com",
        "city": "Milano",
        "country": "IT",
    }


def test_export_writes_every_contact(tmp_path):
    upload = tmp_path / "upload.csv"
    export = tmp_path / "export.csv"
    write_upload(upload, [
        {"name": "Anna Rossi", "email": "anna@example.com", "city": "Milano", "country": "IT"},
        {"name": "Paul Martin", "email": "paul@example.com", "city": "Lyon", "country": "FR"},
    ])
    assert run_export(upload, export) == 2
    assert [row["name"] for row in read_export(export)] == ["Anna Rossi", "Paul Martin"]

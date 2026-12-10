"""Contact export for Nuvola, a fictional B2B customer data platform.

Customers upload their contacts as a CSV file. Nuvola cleans them and
writes a CSV file that their CRM can import.
"""
import csv
import sys

FIELDS = ["name", "email", "city", "country"]


def load_contacts(path):
    """Read the CSV file a customer uploaded.

    Older Windows tools save files as Latin-1, so read uploads that way.
    """
    with open(path, encoding="latin-1", newline="") as f:
        return list(csv.DictReader(f))


def clean_contact(contact):
    """Trim spaces, lowercase the email and uppercase the country code."""
    return {
        "name": " ".join(contact["name"].split()),
        "email": contact["email"].strip().lower(),
        "city": contact["city"].strip(),
        "country": contact["country"].strip().upper(),
    }


def export_contacts(contacts, path):
    """Write a CSV file that Excel and CRMs open correctly (UTF-8 with BOM)."""
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        for contact in contacts:
            writer.writerow(clean_contact(contact))


def run_export(upload_path, export_path):
    """Load an upload, clean it and write the export. Returns the number of contacts."""
    contacts = load_contacts(upload_path)
    export_contacts(contacts, export_path)
    return len(contacts)


if __name__ == "__main__":
    count = run_export(sys.argv[1], sys.argv[2])
    print(f"Exported {count} contacts to {sys.argv[2]}:")
    with open(sys.argv[2], encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            print(f"  {row['name']} ({row['city']}, {row['country']})")

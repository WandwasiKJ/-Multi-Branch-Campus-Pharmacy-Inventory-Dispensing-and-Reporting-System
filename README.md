# Campus Pharmacy Management System

A desktop application for managing medicine inventory and prescription dispensing across multiple campus pharmacy branches. It combines an object-oriented Python domain model, a SQLite database, and a Tkinter graphical interface.

> **Project status:** Educational/demo software. It is not intended for real patient care or production pharmacy operations.

## What it does

- **Dashboard:** View summary counts for medicines, branches, prescriptions, pending prescriptions, and low-stock records.
- **Medicine catalog:** Register ordinary and controlled medicines with a code, name, unit price, and reorder level. Input validation helps prevent invalid values and duplicate codes.
- **Branch inventory:** Register pharmacy branches, receive stock, and view stock by branch and medicine.
- **Prescriptions:** Create prescriptions with one or more medicine lines, a patient ID, branch, and prescriber. New prescriptions start with a `pending` status.
- **Safe dispensing:** Validate prescription status, branch stock, and prescriber authorization for controlled medicines. Stock deductions and the status change are committed together; failed dispensing rolls back without partial stock changes.
- **Low-stock report:** Review inventory against medicine reorder levels, filter by branch, and identify stock at or below its reorder level.

## Technology

- Python 3
- Tkinter for the desktop interface
- SQLite for persistent local storage
- Python standard library; `requirements.txt` currently has no third-party packages

## Getting started

### Prerequisites

- A Python 3 installation with Tkinter available.
- Git, if you are cloning the repository.

Check that Python and Tkinter are available:

```bash
python --version
python -m tkinter
```

The second command should open a small Tkinter window. Close it to continue.

### Install

Clone the repository and enter its folder:

```bash
git clone https://github.com/WandwasiKJ/-Multi-Branch-Campus-Pharmacy-Inventory-Dispensing-and-Reporting-System.git
cd -Multi-Branch-Campus-Pharmacy-Inventory-Dispensing-and-Reporting-System
```

No third-party packages are currently required. A virtual environment is optional:

```bash
python -m venv .venv
```

Activate it before running the application if you created one:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
source .venv/bin/activate
```

### Initialize and run

Create the database tables:

```bash
python main.py --init-db
```

Optionally add fictional demonstration records:

```bash
python main.py --seed
```

Launch the desktop application:

```bash
python main.py
```

The SQLite database is stored at `data/pharmacy.db`. The `--seed` option initializes the schema and inserts sample medicines, branches, stock, and prescribers. Sample records are fictional; existing records with the same keys are left unchanged.

## Typical workflow

1. Register medicines, including their ordinary/controlled category and reorder level.
2. Register each pharmacy branch.
3. Receive stock into the appropriate branch.
4. Create prescriptions with their medicine lines.
5. In **Dispensing**, select a pending prescription and confirm dispensing.
   This deducts the medicine quantities from that branch's stock and updates
   the prescription status.
6. Review **Low Stock Reports**, optionally filtering by branch, to identify stock that needs replenishment.

For controlled medicines, dispensing requires an active record for the prescription's prescriber in `authorised_prescribers`. The demo seed data includes fictional authorized and inactive prescribers.

## Run the tests

The automated tests use Python's built-in `unittest` framework:

```bash
python -m unittest discover -s tests -t tests -v
```

The tests cover database and domain behavior, prescription creation, dispensing validations, stock updates, and transaction rollback.

## Project layout

```text
.
├── main.py                     # Application entry point and database CLI options
├── database/
│   ├── db_manager.py           # SQLite connection and schema initialization
│   ├── schema.sql              # Database tables and relationships
│   └── seed_data.py            # Fictional demonstration data
├── models/                     # Medicine, branch, stock, and prescription models
├── services/
│   ├── pharmacy_service.py     # Catalog, branch, stock, and prescription operations
│   └── dispensing_service.py   # Validated, transactional dispensing
├── ui/
│   └── app.py                  # Tkinter application screens
├── tests/                      # Automated unittest suite
├── data/
│   └── pharmacy.db            # Local SQLite database (created/used at runtime)
└── requirements.txt            # Third-party dependencies (currently empty)
```

## Data and deployment notes

The application stores data in a local SQLite database. Use fictional or otherwise non-sensitive data when evaluating this project. The current implementation is a desktop prototype and does not provide production-grade user authentication, access controls, encryption, audit trails, backups, or regulatory validation. It should not be used to store real patient information or make clinical decisions.

## License

No license is currently specified in this repository. Contact the repository owner before redistributing or reusing the project.

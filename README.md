# SharedFund

**A shared finance manager for families and communities.**

SharedFund aims to help people manage money for shared needs and goals with clearer contributions, spending records, and accountability.

## Why SharedFund?

Families often manage household expenses informally, making it difficult to track who contributed, what money was spent on, and how much remains. The same challenge applies to villages, neighbourhoods, and volunteer groups collecting money for common goals.

SharedFund is intended to bring these activities into one transparent place—from household bills and children's pocket money to community festivals, shared resources, local development, and support for people in need.

## Planned features

- **Groups and members:** Create family, neighbourhood, village, or community groups.
- **Shared funds:** Track contributions, expenses, and available balances.
- **Expense requests and approvals:** Let members request funds and record approval decisions.
- **Budgets and savings goals:** Plan for household needs and community projects.
- **Pocket money:** Allocate and track children's allowances.
- **Transaction history:** Keep an understandable record of where shared money goes.
- **Reports:** Summarise contributions, spending, and progress towards goals.

## Current status

SharedFund is an early Python and Streamlit prototype. The existing code supports basic account creation, PIN hashing and verification, deposit and withdrawal operations, and local JSON-based transaction records.

The group-based features above are planned; they are not yet implemented. The next development step is to move from individual account records to groups, members, shared funds, expense requests, and approvals.

> **Note:** The current prototype is for local record-keeping only. It does not connect to bank accounts, hold funds, or transfer real money. Use synthetic data while developing.

## Tech stack

- Python
- Streamlit
- JSON file storage (prototype)
- PBKDF2-HMAC-SHA256 for PIN hashing

## Run locally

```bash
git clone <repository-url>
cd <repository-folder>
python -m pip install streamlit
streamlit run app.py
```

## Data safety

Do not commit personal or financial data, PINs, transaction histories, or secrets. Keep local data files out of version control. Before any multi-user or real-world deployment, SharedFund will need proper authentication, permissions, secure storage, backups, audit logs, and appropriate legal and compliance review.

---

*Shared money. Clear responsibilities. Stronger communities.*

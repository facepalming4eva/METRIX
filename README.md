# METRIX — Commercial Intelligence Platform

METRIX is a local-first Streamlit application for turning sales workbooks into a commercial review: executive overview, customer activity, product portfolio, channel/region contribution, a written management report, data-quality exceptions and Excel exports.

## 1. Run locally

Recommended: Python 3.11 or newer.

### Windows PowerShell

```powershell
cd C:\path\to\METRIX_FINAL
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed in the terminal (normally `http://localhost:8501`). Keep the terminal open while using the app. Press `Ctrl+C` in the terminal to stop it.

## 2. First run

1. Upload a CSV or Excel workbook in the sidebar, or choose **Load synthetic demo** to explore METRIX using invented data.
2. Open **Data Setup**.
3. Select one worksheet or combine worksheets. Combining is appropriate only when the tabs share a consistent column meaning and structure.
4. Map the transaction date and sales value (or quantity × unit price). Map customer, invoice, product, channel, category and region where available.
5. Choose the correct date convention and run the analysis.
6. Review the Overview, Customers, Products, Channels & Regions and Management Report pages.
7. Export the written report and analysis workbook from the report/export pages.

## 3. Data handling and interpretation

- The main analysis includes positive, valid sales records only.
- Cancellation invoices beginning with `C`, negative sales/quantity records, zero sales values, non-positive quantities and invalid dates/amounts are excluded from the main sales metrics and listed in **Data Quality & Export**.
- The report is therefore a positive-sales analysis, not a reconciled net-sales or statutory financial statement.
- Customer activity thresholds are configurable. Select thresholds that reflect the real ordering cadence of the business. The latest transaction date in the selected data is the reference date.
- The comparable-period calculation compares the latest three fully elapsed calendar months with the three complete months immediately before them. It does not compare a partial month as though it were complete.
- ABC product classes use cumulative sales value (80% / 95% thresholds). They are not profitability classifications.
- The Rule Studio is an illustrative one-threshold scenario tool only. It is not an official incentive calculator and must not be used for settlement, payroll or distributor payout.
- METRIX does not infer margin, credit risk, fraud, lost revenue or forecast sales from fields that are not present and validated.

## 4. Using company-confidential data

For confidential RAK or other company data, run METRIX locally or in an IT-approved private environment. Do not place source workbooks in a public GitHub repository, a public Streamlit deployment, an unapproved cloud drive or a third-party service. Obtain the company's written approval before using its data in a personal portfolio or external deployment. The `.gitignore` excludes common sales workbook formats, but still check every file before committing.

## 5. Deployment

The application can be deployed to a private server or approved internal platform that supports Streamlit. Before exposing it beyond localhost, configure authentication, access controls, TLS, private storage, backups, logging and a retention policy with the organisation's IT/security team. A public Streamlit Community Cloud deployment is **not suitable for confidential company sales data** unless the company has explicitly approved that environment and its data handling.

## 6. Project structure

```text
METRIX_FINAL/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .streamlit/
    └── config.toml
```

### Container build (private infrastructure)

```bash
docker build -t metrix:1.0 .
docker run --rm -p 8501:8501 metrix:1.0
```

For company data, expose this container only through an organisation-approved private network and place it behind company SSO / an authenticated reverse proxy. The app itself does not implement enterprise identity management.

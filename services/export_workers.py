import pandas as pd
from io import BytesIO

def export_active_workers_to_excel(workers_by_type: dict):
    rows = []

    for affiliation_type, workers in workers_by_type.items():
        for w in workers:
            rows.append({
                "Worker ID": w.id,
                "Name": w.name,
                "CC": w.cc,
                "Address": w.address,
                "Phone Number": w.phone,

                "Affiliation Type": affiliation_type,

                "EPS Name": w.eps_name,
                "EPS Start Date": w.eps_affiliation_date,
                "EPS End Date": w.eps_end_date,

                "Pension": w.pension_name,

                "CCF Name": w.ccf_name,
                "CCF Start Date": w.ccf_affiliation_date,
                "CCF End Date": w.ccf_end_date,

                "ARL Name": w.arl_name,
                "ARL Start Date": w.arl_affiliation_date,
                "ARL End Date": w.arl_end_date,
            })

    df = pd.DataFrame(rows)

    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(
            writer,
            sheet_name="Active Workers",
            index=False
        )

    output.seek(0)
    return output
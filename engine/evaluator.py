from engine.connectors import get_sqlite_tables, get_sqlite_columns


SENSITIVE_PATTERNS = {
    "email", "ssn", "dob", "salary", "phone", "address",
    "first_name", "last_name", "full_name"
}


def evaluate_sqlite_governance(conn):
    tables = get_sqlite_tables(conn)

    findings = []
    total_tables = len(tables)
    total_columns = 0
    sensitive_columns = 0
    audit_ready_tables = 0

    for table in tables:
        columns = get_sqlite_columns(conn, table)
        total_columns += len(columns)

        column_names = {c["column_name"].lower() for c in columns}

        matched_sensitive = [
            c["column_name"]
            for c in columns
            if c["column_name"].lower() in SENSITIVE_PATTERNS
        ]
        sensitive_columns += len(matched_sensitive)

        if matched_sensitive:
            findings.append({
                "domain": "Data Governance",
                "severity": "High",
                "object": table,
                "issue": f"Potential sensitive columns detected: {', '.join(matched_sensitive)}"
            })

        if {"created_at", "updated_at"}.issubset(column_names):
            audit_ready_tables += 1
        else:
            findings.append({
                "domain": "Monitoring",
                "severity": "Medium",
                "object": table,
                "issue": "Missing standard audit fields such as created_at and updated_at"
            })

    metadata_score = 4 if total_tables > 0 else 0
    data_gov_score = max(1, 5 - min(4, sensitive_columns))
    monitoring_score = round((audit_ready_tables / total_tables) * 5, 2) if total_tables else 0
    risk_score = 2 if sensitive_columns > 0 else 4

    auto_scores = {
        "Policy": 2.0,
        "Risk Management": risk_score,
        "Monitoring": monitoring_score,
        "Data Governance": data_gov_score,
    }

    return {
        "tables_scanned": total_tables,
        "columns_scanned": total_columns,
        "findings": findings,
        "auto_scores": auto_scores,
    }
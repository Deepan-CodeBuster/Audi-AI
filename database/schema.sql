---Department Table---
CREATE TABLE departments (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

---Auditors Table---
CREATE TABLE auditors (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    designation VARCHAR(100)
);

---Audits Table---
CREATE TABLE audits (
    id SERIAL PRIMARY KEY,

    audit_name VARCHAR(255),

    audit_type VARCHAR(100),

    department_id INTEGER
    REFERENCES departments(id),

    auditor_id INTEGER
    REFERENCES auditors(id),

    status VARCHAR(50),

    planned_date DATE,

    completed_date DATE,

    score NUMERIC(5,2)
);

---Findings Table---
CREATE TABLE findings (

    id SERIAL PRIMARY KEY,

    audit_id INTEGER
    REFERENCES audits(id),

    severity VARCHAR(20),

    status VARCHAR(20),

    created_at TIMESTAMP,

    closed_at TIMESTAMP
);

---Corrective Actions Table---
CREATE TABLE corrective_actions (

    id SERIAL PRIMARY KEY,

    finding_id INTEGER
    REFERENCES findings(id),

    owner VARCHAR(100),

    due_date DATE,

    status VARCHAR(20)
);
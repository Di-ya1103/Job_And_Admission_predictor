"""
Shared constants used across the project.
"""

REGIONS = [
    "Gujarat", "Maharashtra", "Rajasthan", "Delhi", "Karnataka",
    "Tamil Nadu", "Kerala", "West Bengal", "Uttar Pradesh",
    "Madhya Pradesh", "Andhra Pradesh", "Telangana", "Punjab",
    "Haryana", "Bihar", "Odisha", "Jharkhand", "Assam",
    "Himachal Pradesh", "Uttarakhand",
]

COURSES = [
    ("engineering",      "Engineering"),
    ("medicine",         "Medicine / MBBS"),
    ("law",              "Law / LLB"),
    ("business",         "Business / MBA"),
    ("arts",             "Arts & Humanities"),
    ("science",          "Pure Sciences (B.Sc)"),
    ("computer_science", "Computer Science"),
    ("data_science",     "Data Science & AI"),
    ("design",           "Design (B.Des / M.Des)"),
    ("education",        "Education / B.Ed"),
]

EXPERIENCE_LEVELS = [
    ("entry",  "Entry Level (0–2 years)"),
    ("mid",    "Mid Level (3–5 years)"),
    ("senior", "Senior Level (6+ years)"),
]

CHANCE_COLORS = {
    "High":   "#10b981",   # green
    "Medium": "#f59e0b",   # amber
    "Low":    "#ef4444",   # red
}

GROWTH_COLORS = {
    "Growing Fast": "#10b981",
    "Growing":      "#6366f1",
    "Stable":       "#f59e0b",
    "Declining":    "#ef4444",
}

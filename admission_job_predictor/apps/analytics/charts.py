"""
Chart configuration helpers for Chart.js.
These functions return ready-to-serialize chart config dicts.
"""


def build_line_chart(labels: list, values: list, label: str = "Count") -> dict:
    return {
        "type": "line",
        "data": {
            "labels": labels,
            "datasets": [{
                "label": label,
                "data": values,
                "borderColor": "#6366f1",
                "backgroundColor": "rgba(99,102,241,0.15)",
                "fill": True,
                "tension": 0.4,
                "pointRadius": 4,
            }]
        },
        "options": {
            "responsive": True,
            "plugins": {"legend": {"display": True}},
            "scales": {"y": {"beginAtZero": True}},
        }
    }


def build_doughnut_chart(labels: list, values: list) -> dict:
    colors = ["#6366f1", "#22d3ee", "#f59e0b", "#10b981", "#ef4444", "#a855f7"]
    return {
        "type": "doughnut",
        "data": {
            "labels": labels,
            "datasets": [{
                "data": values,
                "backgroundColor": colors[:len(labels)],
                "borderWidth": 2,
            }]
        },
        "options": {
            "responsive": True,
            "plugins": {"legend": {"position": "bottom"}},
        }
    }


def build_bar_chart(labels: list, values: list, label: str = "Value",
                    horizontal: bool = False, color: str = "#6366f1") -> dict:
    chart_type = "bar"
    return {
        "type": chart_type,
        "data": {
            "labels": labels,
            "datasets": [{
                "label": label,
                "data": values,
                "backgroundColor": color,
                "borderRadius": 6,
            }]
        },
        "options": {
            "responsive": True,
            "indexAxis": "y" if horizontal else "x",
            "plugins": {"legend": {"display": False}},
            "scales": {"x": {"beginAtZero": True}},
        }
    }

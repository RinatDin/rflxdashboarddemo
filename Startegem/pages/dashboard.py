import reflex as rx
from Startegem.sidebar import sidebar
from typing import List

COLUMNS: List[str] = [
    "Date",
    "Plan Type",
    "Customer",
    "Amount",
    "Sales Rep",
    "Status",
]


class DashboardState(rx.State):
    """State management for dashboard data"""
    
    # Sample business data - Sales transactions
    data: List[List] = [
        ["2024-01-15", "Enterprise Plan", "Acme Corp", "$12,500", "John Smith", "Completed"],
        ["2024-01-14", "Professional Plan", "TechStart Inc", "$5,200", "Sarah Johnson", "Completed"],
        ["2024-01-14", "Starter Plan", "Local Bakery", "$1,200", "Mike Davis", "Completed"],
        ["2024-01-13", "Enterprise Plan", "Global Solutions", "$15,800", "John Smith", "Pending"],
        ["2024-01-12", "Professional Plan", "Design Studio", "$5,200", "Emma Wilson", "Completed"],
        ["2024-01-12", "Starter Plan", "Coffee Shop", "$1,200", "Mike Davis", "Completed"],
        ["2024-01-11", "Enterprise Plan", "Finance Group", "$12,500", "John Smith", "Completed"],
        ["2024-01-10", "Professional Plan", "Marketing Agency", "$5,200", "Sarah Johnson", "Failed"],
        ["2024-01-09", "Starter Plan", "Fitness Center", "$1,200", "Emma Wilson", "Completed"],
        ["2024-01-08", "Enterprise Plan", "Tech Innovations", "$15,800", "John Smith", "Completed"],
    ]
    
    query: str = ""

    def set_query(self, value: str):
        """Update search keyword."""
        self.query = value
    
    # Summary metrics
    @rx.var
    def total_revenue(self) -> str:
        """Calculate total revenue from completed sales"""
        total = 0
        for row in self.data:
            if row[5] == "Completed":  # Status column
                amount = row[3].replace("$", "").replace(",", "")
                total += float(amount)
        return f"${total:,.0f}"
    
    @rx.var
    def total_transactions(self) -> int:
        """Count total transactions"""
        return len(self.data)
    
    @rx.var
    def completed_rate(self) -> str:
        """Calculate completion rate"""
        completed = sum(1 for row in self.data if row[5] == "Completed")
        rate = (completed / len(self.data)) * 100 if self.data else 0
        return f"{rate:.1f}%"

    @rx.var
    def filtered_data(self) -> List[List]:
        """Filter rows by the search keyword."""
        if not self.query:
            return self.data
        needle = self.query.lower()
        return [
            row for row in self.data
            if any(needle in str(cell).lower() for cell in row)
        ]

    @rx.var
    def filtered_count(self) -> int:
        """Number of rows after filtering."""
        return len(self.filtered_data)


def metric_card(title: str, value: str, icon: str, color: str):
    """Reusable metric card component"""
    return rx.box(
        rx.hstack(
            rx.box(
                rx.icon(icon, size=24),
                padding="0.75rem",
                border_radius="8px",
                background=f"{color}20",
                color=color,
            ),
            rx.vstack(
                rx.text(
                    title,
                    font_size="0.875rem",
                    color="#a0aec0",
                    font_weight="500",
                ),
                rx.text(
                    value,
                    font_size="1.5rem",
                    font_weight="700",
                    color="white",
                ),
                align_items="start",
                spacing="0",
            ),
            spacing="3",
            align_items="center",
        ),
        padding="1.5rem",
        border="1px solid #2d3748",
        border_radius="8px",
        background="rgba(255, 255, 255, 0.02)",
    )


def status_badge(status: str) -> rx.Component:
    """Chip-style badge for transaction status."""
    color_map = {
        "Completed": ("rgba(16, 185, 129, 0.18)", "#34d399"),
        "Pending": ("rgba(234, 179, 8, 0.18)", "#fbbf24"),
        "Failed": ("rgba(248, 113, 113, 0.18)", "#f87171"),
    }
    background, color = color_map.get(
        status, ("rgba(148, 163, 184, 0.18)", "#94a3b8")
    )
    return rx.box(
        rx.text(status, font_size="0.75rem", font_weight="600", color=color),
        padding_x="0.75rem",
        padding_y="0.25rem",
        border_radius="999px",
        background=background,
        border=f"1px solid {color}33",
    )


def transaction_table() -> rx.Component:
    """Custom table styled to match the rest of the dashboard."""
    header_cells = [
        rx.table.column_header_cell(
            rx.hstack(
                rx.text(
                    column,
                    font_weight="600",
                    font_size="0.85rem",
                    color="#e2e8f0",
                ),
                rx.icon("chevrons-up-down", size=14, color="#475569"),
                spacing="1",
                align_items="center",
            ),
            padding_y="0.75rem",
            padding_x="1rem",
            border_bottom="1px solid rgba(148, 163, 184, 0.15)",
        )
        for column in COLUMNS
    ]

    body_rows = rx.foreach(
        DashboardState.filtered_data,
        lambda row: rx.table.row(
            rx.table.cell(
                rx.text(row[0], font_weight="600", color="#f8fafc"),
                padding_x="1rem",
                padding_y="0.9rem",
                border_bottom="1px solid rgba(148, 163, 184, 0.08)",
            ),
            rx.table.cell(
                rx.text(row[1], color="#cbd5f5"),
                padding_x="1rem",
                padding_y="0.9rem",
                border_bottom="1px solid rgba(148, 163, 184, 0.08)",
            ),
            rx.table.cell(
                rx.text(row[2], color="#cbd5f5"),
                padding_x="1rem",
                padding_y="0.9rem",
                border_bottom="1px solid rgba(148, 163, 184, 0.08)",
            ),
            rx.table.cell(
                rx.text(row[3], font_weight="600", color="#f472b6"),
                padding_x="1rem",
                padding_y="0.9rem",
                border_bottom="1px solid rgba(148, 163, 184, 0.08)",
            ),
            rx.table.cell(
                rx.text(row[4], color="#cbd5f5"),
                padding_x="1rem",
                padding_y="0.9rem",
                border_bottom="1px solid rgba(148, 163, 184, 0.08)",
            ),
            rx.table.cell(
                status_badge(row[5]),
                padding_x="1rem",
                padding_y="0.9rem",
                border_bottom="1px solid rgba(148, 163, 184, 0.08)",
            ),
            _hover={"background": "rgba(255, 255, 255, 0.02)"},
            transition="background 0.2s ease",
        ),
    )

    empty_state = rx.table.row(
        rx.table.cell(
            rx.vstack(
                rx.icon("alert-circle", size=20, color="#94a3b8"),
                rx.text(
                    "Нет результатов по текущему запросу",
                    color="#94a3b8",
                    font_size="0.85rem",
                ),
                spacing="2",
                align_items="center",
            ),
            col_span=len(COLUMNS),
            padding="2rem",
            style={"textAlign": "center"},
        )
    )

    return rx.table.root(
        rx.table.header(
            rx.table.row(
                *header_cells,
                background="rgba(15, 23, 42, 0.85)",
            ),
        ),
        rx.table.body(
            rx.cond(
                DashboardState.filtered_count > 0,
                body_rows,
                empty_state,
            )
        ),
        variant="surface",
        size="3",
        width="100%",
        background="rgba(15, 23, 42, 0.7)",
        border_radius="12px",
        border="1px solid rgba(148, 163, 184, 0.25)",
        overflow="hidden",
        style={"backdrop_filter": "blur(18px)"},
    )


def dashboard() -> rx.Component:
    return rx.hstack(
        sidebar(),
        
        # Main content area
        rx.box(
            # Page header
            rx.vstack(
                rx.heading("Дашборд", size="8"),
                rx.text(
                    "Обзор ключевых бизнес-метрик и последние транзакции",
                    color="#a0aec0",
                ),
                align_items="start",
                spacing="2",
                margin_bottom="2rem",
            ),
            
            # Metrics summary cards
            rx.grid(
                metric_card(
                    "Total Revenue",
                    DashboardState.total_revenue,
                    "dollar-sign",
                    "#10b981",
                ),
                metric_card(
                    "Transactions",
                    DashboardState.total_transactions,
                    "shopping-cart",
                    "#3b82f6",
                ),
                metric_card(
                    "Success Rate",
                    DashboardState.completed_rate,
                    "trending-up",
                    "#8b5cf6",
                ),
                columns="3",
                spacing="4",
                margin_bottom="2rem",
            ),
            
            # Data table section
            rx.box(
                rx.vstack(
                    rx.hstack(
                        rx.heading("Recent Transactions", size="6"),
                        rx.badge(
                            f"{DashboardState.total_transactions} total",
                            color_scheme="blue",
                        ),
                        justify="between",
                        width="100%",
                    ),
                    rx.hstack(
                        rx.input(
                            placeholder="Type a keyword...",
                            value=DashboardState.query,
                            on_change=DashboardState.set_query,
                            variant="soft",
                            size="3",
                            width="100%",
                            max_width="22rem",
                            style={
                                "background": "rgba(15, 23, 42, 0.7)",
                                "border": "1px solid rgba(148, 163, 184, 0.35)",
                                "color": "white",
                            },
                        ),
                        rx.spacer(),
                        rx.hstack(
                            rx.text("Showing", color="#94a3b8", font_size="0.85rem"),
                            rx.text(
                                DashboardState.filtered_count,
                                color="white",
                                font_weight="600",
                            ),
                            rx.text("of", color="#94a3b8", font_size="0.85rem"),
                            rx.text(
                                DashboardState.total_transactions,
                                color="white",
                                font_weight="600",
                            ),
                            rx.text("results", color="#94a3b8", font_size="0.85rem"),
                            spacing="1",
                            align_items="center",
                        ),
                        align_items="center",
                        width="100%",
                    ),
                    transaction_table(),
                    width="100%",
                    spacing="4",
                ),
                padding="1.5rem",
                border="1px solid #2d3748",
                border_radius="8px",
                background="rgba(255, 255, 255, 0.02)",
            ),
            
            padding="2rem",
            width="100%",
            overflow_y="auto",
        ),
        
        width="100%",
        height="100vh",
        spacing="0",
        align_items="start",
    )

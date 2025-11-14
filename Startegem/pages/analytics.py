import reflex as rx
from Startegem.sidebar import sidebar

# Different datasets for different chart types
area_data = [
    {"name": "Jan", "value": 4000},
    {"name": "Feb", "value": 3000},
    {"name": "Mar", "value": 2000},
    {"name": "Apr", "value": 2780},
    {"name": "May", "value": 1890},
]

bar_data = [
    {"category": "Product A", "sales": 4000},
    {"category": "Product B", "sales": 3000},
    {"category": "Product C", "sales": 2000},
    {"category": "Product D", "sales": 2780},
]

line_data = [
    {"month": "Jan", "users": 400, "sessions": 2400},
    {"month": "Feb", "users": 300, "sessions": 1398},
    {"month": "Mar", "users": 200, "sessions": 9800},
    {"month": "Apr", "users": 278, "sessions": 3908},
    {"month": "May", "users": 189, "sessions": 4800},
]

scatter_data = [
    {"x": 100, "y": 200, "z": 200},
    {"x": 120, "y": 100, "z": 260},
    {"x": 170, "y": 300, "z": 400},
    {"x": 140, "y": 250, "z": 280},
    {"x": 150, "y": 400, "z": 500},
]

pie_data = [
    {"name": "Desktop", "value": 400},
    {"name": "Mobile", "value": 300},
    {"name": "Tablet", "value": 300},
]

radar_data = [
    {"metric": "Quality", "A": 120, "B": 110},
    {"metric": "Price", "A": 98, "B": 130},
    {"metric": "Service", "A": 86, "B": 130},
    {"metric": "Delivery", "A": 99, "B": 100},
    {"metric": "Support", "A": 85, "B": 90},
]

composed_data = [
    {"name": "Jan", "revenue": 4000, "profit": 2400, "target": 2400},
    {"name": "Feb", "revenue": 3000, "profit": 1398, "target": 2210},
    {"name": "Mar", "revenue": 2000, "profit": 9800, "target": 2290},
    {"name": "Apr", "revenue": 2780, "profit": 3908, "target": 2000},
]

# Chart Components
def area_chart():
    return rx.recharts.area_chart(
        rx.recharts.area(
            data_key="value",
            stroke="#8884d8",
            fill="#8884d8",
        ),
        rx.recharts.x_axis(data_key="name"),
        rx.recharts.y_axis(),
        rx.recharts.cartesian_grid(stroke_dasharray="3 3"),
        rx.recharts.tooltip(),
        data=area_data,
        width="100%",
        height=200,
    )

def bar_chart():
    return rx.recharts.bar_chart(
        rx.recharts.bar(
            data_key="sales",
            fill="#82ca9d",
        ),
        rx.recharts.x_axis(data_key="category"),
        rx.recharts.y_axis(),
        rx.recharts.cartesian_grid(stroke_dasharray="3 3"),
        rx.recharts.tooltip(),
        data=bar_data,
        width="100%",
        height=200,
    )

def line_chart():
    return rx.recharts.line_chart(
        rx.recharts.line(
            data_key="users",
            stroke="#8884d8",
        ),
        rx.recharts.line(
            data_key="sessions",
            stroke="#82ca9d",
        ),
        rx.recharts.x_axis(data_key="month"),
        rx.recharts.y_axis(),
        rx.recharts.cartesian_grid(stroke_dasharray="3 3"),
        rx.recharts.tooltip(),
        rx.recharts.legend(),
        data=line_data,
        width="100%",
        height=200,
    )

def scatter_chart():
    return rx.recharts.scatter_chart(
        rx.recharts.scatter(
            data=scatter_data,
            data_key="y",
            fill="#8884d8",
        ),
        rx.recharts.x_axis(data_key="x", type_="number"),
        rx.recharts.y_axis(data_key="y", type_="number"),
        rx.recharts.cartesian_grid(stroke_dasharray="3 3"),
        rx.recharts.tooltip(),
        data=scatter_data,
        width="100%",
        height=200,
    )

def pie_chart():
    return rx.recharts.pie_chart(
        rx.recharts.pie(
            data=pie_data,
            data_key="value",
            name_key="name",
            cx="50%",
            cy="50%",
            fill="#8884d8",
            label=True,
        ),
        rx.recharts.tooltip(),
        width="100%",
        height=200,
    )

def radar_chart():
    return rx.recharts.radar_chart(
        rx.recharts.radar(
            data_key="A",
            stroke="#8884d8",
            fill="#8884d8",
            fill_opacity=0.6,
        ),
        rx.recharts.radar(
            data_key="B",
            stroke="#82ca9d",
            fill="#82ca9d",
            fill_opacity=0.6,
        ),
        rx.recharts.polar_grid(),
        rx.recharts.polar_angle_axis(data_key="metric"),
        rx.recharts.polar_radius_axis(),
        rx.recharts.legend(),
        data=radar_data,
        width="100%",
        height=200,
    )

def composed_chart():
    """Combines multiple chart types"""
    return rx.recharts.composed_chart(
        rx.recharts.bar(
            data_key="profit",
            fill="#82ca9d",
        ),
        rx.recharts.line(
            data_key="revenue",
            stroke="#8884d8",
        ),
        rx.recharts.line(
            data_key="target",
            stroke="#ff7300",
            stroke_dasharray="5 5",
        ),
        rx.recharts.x_axis(data_key="name"),
        rx.recharts.y_axis(),
        rx.recharts.cartesian_grid(stroke_dasharray="3 3"),
        rx.recharts.tooltip(),
        rx.recharts.legend(),
        data=composed_data,
        width="100%",
        height=200,
    )

def radial_bar_chart():
    return rx.recharts.radial_bar_chart(
        rx.recharts.radial_bar(
            data_key="value",
            fill="#8884d8",
        ),
        rx.recharts.legend(),
        data=[
            {"name": "A", "value": 31, "fill": "#8884d8"},
            {"name": "B", "value": 26, "fill": "#83a6ed"},
            {"name": "C", "value": 20, "fill": "#8dd1e1"},
        ],
        width="100%",
        height=200,
    )

def funnel_chart():
    return rx.recharts.funnel_chart(
        rx.recharts.funnel(
            data_key="value",
            data=[
                {"name": "Visits", "value": 5000},
                {"name": "Signups", "value": 3000},
                {"name": "Active", "value": 1500},
                {"name": "Paying", "value": 800},
            ],
        ),
        width="100%",
        height=200,
    )

# Reusable card wrapper
def chart_card(title: str, chart_component):
    return rx.box(
        rx.vstack(
            rx.text(
                title,
                font_weight="600",
                font_size="0.9rem",
                color="#a0aec0",
            ),
            chart_component,
            align_items="start",
            spacing="2",
            width="100%",
        ),
        padding="1rem",
        border="1px solid #2d3748",
        border_radius="8px",
        background="rgba(255, 255, 255, 0.02)",
        _hover={
            "background": "rgba(255, 255, 255, 0.04)",
            "border_color": "#4a5568",
        },
    )

def analytics() -> rx.Component:
    return rx.hstack(
        sidebar(),
        
        rx.box(
            # Page header
            rx.vstack(
                rx.heading("Аналитика", size="8"),
                rx.text("Здесь будет содержание новой страницы."),
                align_items="start",
                spacing="2",
                margin_bottom="2rem",
            ),
            
            # 3x3 Grid with different chart types
            rx.grid(
                # Row 1
                chart_card("Revenue Trend", area_chart()),
                chart_card("Product Sales", bar_chart()),
                chart_card("User Analytics", line_chart()),
                
                # Row 2
                chart_card("Performance Scatter", scatter_chart()),
                chart_card("Traffic Sources", pie_chart()),
                chart_card("Metrics Comparison", radar_chart()),
                
                # Row 3
                chart_card("Revenue vs Profit", composed_chart()),
                chart_card("Completion Rate", radial_bar_chart()),
                chart_card("Conversion Funnel", funnel_chart()),
                
                columns="3",
                spacing="4",
                width="100%",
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

import reflex as rx
from Startegem.sidebar import sidebar
from typing import List

PROJECTS: List[dict] = [
    {
        "id": 1,
        "name": "Analytics Platform Migration",
        "description": "Migrate legacy analytics system to new cloud infrastructure with improved performance and scalability.",
        "category": "Development",
        "progress": 75,
        "due_date": "2024-03-15",
        "status": "In Progress",
        "team": ["John Smith", "Sarah Johnson", "Mike Davis"],
        "budget": "$125,000",
    },
    {
        "id": 2,
        "name": "Q1 Marketing Campaign",
        "description": "Launch comprehensive digital marketing campaign across social media, email, and content channels.",
        "category": "Marketing",
        "progress": 45,
        "due_date": "2024-02-28",
        "status": "In Progress",
        "team": ["Emma Wilson", "David Brown"],
        "budget": "$45,000",
    },
    {
        "id": 3,
        "name": "UI/UX Redesign",
        "description": "Complete redesign of customer dashboard with focus on user experience and modern design patterns.",
        "category": "Design",
        "progress": 90,
        "due_date": "2024-02-10",
        "status": "Nearly Complete",
        "team": ["Lisa Anderson", "Tom Martinez"],
        "budget": "$67,000",
    },
    {
        "id": 4,
        "name": "API Integration",
        "description": "Integrate third-party payment and CRM APIs to streamline customer onboarding process.",
        "category": "Development",
        "progress": 30,
        "due_date": "2024-04-20",
        "status": "Planning",
        "team": ["John Smith", "Mike Davis", "Sarah Johnson"],
        "budget": "$89,000",
    },
    {
        "id": 5,
        "name": "Customer Success Initiative",
        "description": "Implement new customer success workflows and automated engagement campaigns.",
        "category": "Operations",
        "progress": 60,
        "due_date": "2024-03-01",
        "status": "In Progress",
        "team": ["Emma Wilson", "Lisa Anderson"],
        "budget": "$34,000",
    },
    {
        "id": 6,
        "name": "Security Audit",
        "description": "Comprehensive security review and implementation of enhanced security protocols.",
        "category": "Operations",
        "progress": 20,
        "due_date": "2024-05-15",
        "status": "Planning",
        "team": ["Tom Martinez", "John Smith"],
        "budget": "$78,000",
    },
]


class ProjectsState(rx.State):
    """State management for projects"""
    
    selected_category: str = "All"

    def set_selected_category(self, category: str):
        """Update the active category filter."""
        self.selected_category = category
    
    @rx.var
    def total_projects(self) -> int:
        """Total number of projects."""
        return len(PROJECTS)
    
    @rx.var
    def total_budget(self) -> str:
        """Calculate total budget across all projects"""
        total = sum(
            float(p["budget"].replace("$", "").replace(",", ""))
            for p in PROJECTS
        )
        return f"${total:,.0f}"
    
    @rx.var
    def average_progress_label(self) -> str:
        """Calculate average progress across all projects and return label."""
        if not PROJECTS:
            return "0%"
        avg = sum(p["progress"] for p in PROJECTS) // len(PROJECTS)
        return f"{avg}%"


def get_category_color(category: str) -> str:
    """Returns color scheme based on project category"""
    colors = {
        "Development": "#3b82f6",
        "Marketing": "#8b5cf6",
        "Design": "#ec4899",
        "Operations": "#f59e0b",
    }
    return colors.get(category, "#6b7280")


def progress_bar(progress: int) -> rx.Component:
    """Progress bar component"""
    return rx.box(
        rx.box(
            width=f"{progress}%",
            height="100%",
            background="#10b981",
            border_radius="9999px",
            transition="width 0.5s ease-in-out",
        ),
        width="100%",
        height="8px",
        background="#e5e7eb",
        border_radius="9999px",
        overflow="hidden",
    )


def team_avatars(team: List[str]) -> rx.Component:
    """Display team member initials"""
    return rx.hstack(
        rx.foreach(
            team[:3],  # Show max 3 avatars
            lambda name: rx.box(
                rx.text(
                    name.split()[0][0] + name.split()[1][0],  # Initials
                    font_size="0.75rem",
                    font_weight="600",
                    color="white",
                ),
                width="32px",
                height="32px",
                border_radius="50%",
                background="#3b82f6",
                display="flex",
                align_items="center",
                justify_content="center",
                border="2px solid white",
            ),
        ),
        rx.cond(
            len(team) > 3,
            rx.box(
                rx.text(
                    f"+{len(team) - 3}",
                    font_size="0.75rem",
                    font_weight="600",
                    color="#6b7280",
                ),
                width="32px",
                height="32px",
                border_radius="50%",
                background="#e5e7eb",
                display="flex",
                align_items="center",
                justify_content="center",
            ),
        ),
        spacing="0",
        margin_left="-8px",
    )


def category_badge(category: str) -> rx.Component:
    """Category badge component"""
    return rx.badge(
        category,
        color_scheme=rx.match(
            category,
            ("Development", "blue"),
            ("Marketing", "purple"),
            ("Design", "pink"),
            ("Operations", "yellow"),
            "gray",
        ),
    )


def project_card(project: dict) -> rx.Component:
    """Individual project card"""
    return rx.box(
        # Header
        rx.vstack(
            rx.hstack(
                rx.heading(project["name"], size="5"),
                category_badge(project["category"]),
                justify="between",
                width="100%",
            ),
            rx.text(
                project["description"],
                font_size="0.875rem",
                color="#6b7280",
                height="3rem",
                overflow="hidden",
                text_overflow="ellipsis",
            ),
            align_items="start",
            spacing="2",
            width="100%",
        ),
        
        # Progress section
        rx.box(
            rx.hstack(
                rx.text("Progress", font_size="0.875rem", font_weight="500"),
                rx.text(
                    f"{project['progress']}%",
                    font_size="0.875rem",
                    font_weight="600",
                ),
                justify="between",
                width="100%",
                margin_bottom="0.5rem",
            ),
            progress_bar(project["progress"]),
            margin_top="1rem",
        ),
        
        # Footer - Due date, team, budget
        rx.hstack(
            rx.hstack(
                rx.icon("calendar", size=16, color="#6b7280"),
                rx.text(project["due_date"], font_size="0.875rem", color="#6b7280"),
                spacing="2",
            ),
            rx.hstack(
                rx.icon("dollar-sign", size=16, color="#6b7280"),
                rx.text(project["budget"], font_size="0.875rem", color="#6b7280"),
                spacing="2",
            ),
            justify="between",
            width="100%",
            margin_top="1rem",
            padding_top="1rem",
            border_top="1px solid #e5e7eb",
        ),
        
        # Team avatars
        rx.box(
            team_avatars(project["team"]),
            margin_top="1rem",
        ),
        
        padding="1.5rem",
        border="1px solid #2d3748",
        border_radius="12px",
        background="rgba(255, 255, 255, 0.02)",
        _hover={
            "background": "rgba(255, 255, 255, 0.04)",
            "border_color": "#4a5568",
            "transform": "translateY(-2px)",
        },
        transition="all 0.3s ease",
    )


def summary_card(title: str, value: str, icon: str, color: str) -> rx.Component:
    """Summary metric card"""
    return rx.box(
        rx.hstack(
            rx.box(
                rx.icon(icon, size=24, color=color),
                padding="0.75rem",
                border_radius="8px",
                background=f"{color}20",
            ),
            rx.vstack(
                rx.text(title, font_size="0.875rem", color="#a0aec0"),
                rx.text(value, font_size="1.5rem", font_weight="700"),
                align_items="start",
                spacing="0",
            ),
            spacing="3",
        ),
        padding="1.5rem",
        border="1px solid #2d3748",
        border_radius="8px",
        background="rgba(255, 255, 255, 0.02)",
    )


def projects() -> rx.Component:
    return rx.hstack(
        sidebar(),
        
        # Main content
        rx.box(
            # Header
            rx.vstack(
                rx.heading("Проекты", size="8"),
                rx.text(
                    "Управление проектами и отслеживание прогресса",
                    color="#a0aec0",
                ),
                align_items="start",
                spacing="2",
                margin_bottom="2rem",
            ),
            
            # Summary metrics
            rx.grid(
                summary_card(
                    "Total Projects",
                    ProjectsState.total_projects,
                    "folder",
                    "#3b82f6",
                ),
                summary_card(
                    "Total Budget",
                    ProjectsState.total_budget,
                    "dollar-sign",
                    "#10b981",
                ),
                summary_card(
                    "Avg Progress",
                    ProjectsState.average_progress_label,
                    "trending-up",
                    "#8b5cf6",
                ),
                columns="3",
                spacing="4",
                margin_bottom="2rem",
            ),
            
            # Filter buttons
            rx.hstack(
                rx.button(
                    "All",
                    on_click=lambda: ProjectsState.set_selected_category("All"),
                    variant=rx.cond(
                        ProjectsState.selected_category == "All",
                        "solid",
                        "outline",
                    ),
                ),
                rx.button(
                    "Development",
                    on_click=lambda: ProjectsState.set_selected_category("Development"),
                    variant=rx.cond(
                        ProjectsState.selected_category == "Development",
                        "solid",
                        "outline",
                    ),
                ),
                rx.button(
                    "Marketing",
                    on_click=lambda: ProjectsState.set_selected_category("Marketing"),
                    variant=rx.cond(
                        ProjectsState.selected_category == "Marketing",
                        "solid",
                        "outline",
                    ),
                ),
                rx.button(
                    "Design",
                    on_click=lambda: ProjectsState.set_selected_category("Design"),
                    variant=rx.cond(
                        ProjectsState.selected_category == "Design",
                        "solid",
                        "outline",
                    ),
                ),
                rx.button(
                    "Operations",
                    on_click=lambda: ProjectsState.set_selected_category("Operations"),
                    variant=rx.cond(
                        ProjectsState.selected_category == "Operations",
                        "solid",
                        "outline",
                    ),
                ),
                spacing="2",
                margin_bottom="2rem",
            ),
            
            # Projects grid
            rx.grid(
                *[
                    rx.cond(
                        ProjectsState.selected_category == "All",
                        project_card(project),
                        rx.cond(
                            ProjectsState.selected_category == project["category"],
                            project_card(project),
                            rx.fragment(),
                        ),
                    )
                    for project in PROJECTS
                ],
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

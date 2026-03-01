import flet as ft
import requests
from utils.colors import customTextcolor2

class history(ft.Container):
    def __init__(self, page: ft.Page, on_navigate=None):
        super().__init__()
        self.expand = True
        self.selected_entry = None
        self.alert_dialog = ft.AlertDialog(title=ft.Text(""), content=ft.Text(""))

        def go_to_startup(e):
            page.route = "/startup"
            if on_navigate:
                on_navigate("/startup")

        def load_entries():
            try:
                response = requests.get("http://localhost:8081/journals/")
                if response.status_code == 200:
                    entries = response.json()
                else:
                    entries = []
            except Exception as ex:
                entries = []
            return entries

        def on_row_select(e):
            self.selected_entry = e.control.data  # Store selected entry
            page.update()

        def refresh_entries(e=None):
            entries = load_entries()
            if entries:
                entry_widgets = [
                    ft.DataTable(
                        columns=[
                            ft.DataColumn(ft.Text("Date", color=customTextcolor2)),
                            ft.DataColumn(ft.Text("Mood", color=customTextcolor2)),
                            ft.DataColumn(ft.Text("Entry", color=customTextcolor2)),
                        ],
                        rows=[
                            ft.DataRow(
                                cells=[
                                    ft.DataCell(ft.Text(entry.get('date', ''), color=customTextcolor2)),
                                    ft.DataCell(ft.Text(entry.get('mood', ''), color=customTextcolor2)),
                                    ft.DataCell(ft.Text(entry.get('entry', ''), color=customTextcolor2)),
                                ],
                                data=entry
                            )
                            for entry in entries
                        ],
                    )
                ]
            else:
                entry_widgets = [ft.Text("No entries found.", size=16, color="grey")]
            # Center all UI elements
            self.content.controls = [
                ft.Text("📖 Your Journal History", color=customTextcolor2, size=32, weight=ft.FontWeight.BOLD),
                ft.Container(
                    bgcolor="white",
                    border_radius=15,
                    padding=15,
                    shadow=ft.BoxShadow(
                        blur_radius=10,
                        spread_radius=0,
                        color="#00000015",
                        offset=ft.Offset(0, 4)
                    ),
                    content=ft.Column(controls=entry_widgets, scroll=ft.ScrollMode.AUTO)
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=15,
                    controls=[
                        ft.ElevatedButton(
                            "🔄 Refresh",
                            on_click=refresh_entries,
                            width=120,
                            style=ft.ButtonStyle(
                                text_style=ft.TextStyle(size=14, weight=ft.FontWeight.BOLD)
                            )
                        ),
                        ft.ElevatedButton(
                            "← Back",
                            on_click=go_to_startup,
                            width=120,
                            style=ft.ButtonStyle(
                                text_style=ft.TextStyle(size=14, weight=ft.FontWeight.BOLD)
                            )
                        )
                    ]
                )
            ]
            page.update()

        # Initial load, center everything
        self.content = ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
            controls=[]
        )
        refresh_entries()

    def show_alert(self, title, content):
        self.alert_dialog.title = ft.Text(title)
        self.alert_dialog.content = ft.Text(content)
        self.alert_dialog.open = True
        self.page.dialog = self.alert_dialog
        self.page.update()

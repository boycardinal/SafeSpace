import flet as ft
from utils.colors import customTextcolor2, pastelPink

class startup(ft.Container):
    def __init__(self, page: ft.Page, on_navigate=None):
        super().__init__()

        self.expand = True
        self.bgcolor = pastelPink

        def go_to_log_window(e):
            print("Button clicked: New Entry (logWindow)")
            page.route = "/logWindow"
            if on_navigate:
                on_navigate("/logWindow")

        def go_to_history(e):
            print("Button clicked: History")
            page.route = "/history"
            if on_navigate:
                on_navigate("/history")

        def go_to_resources(e):
            print("Button clicked: Resources")
            page.route = "/resources"
            if on_navigate:
                on_navigate("/resources")

        def go_to_stats(e):
            print("Button clicked: Statistics")
            page.route = "/statsPage"
            if on_navigate:
                on_navigate("/statsPage")

        self.content = ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text("Welcome to Safe Space!", color=customTextcolor2, size=36, weight=ft.FontWeight.BOLD),
                ft.Text("Your personal journaling companion", color=customTextcolor2, size=14, italic=True),
                ft.Divider(color=customTextcolor2, height=30),
                ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=15,
                    controls=[
                        ft.ElevatedButton(
                            "📝 New Entry",
                            on_click=go_to_log_window,
                            width=200,
                            height=50,
                            style=ft.ButtonStyle(
                                text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                            )
                        ),
                        ft.ElevatedButton(
                            "📖 View History",
                            on_click=go_to_history,
                            width=200,
                            height=50,
                            style=ft.ButtonStyle(
                                text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                            )
                        ),
                        ft.ElevatedButton(
                            "🌍 Resources",
                            on_click=go_to_resources,
                            width=200,
                            height=50,
                            style=ft.ButtonStyle(
                                text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                            )
                        ),
                        ft.ElevatedButton(
                            "📊 Statistics",
                            on_click=go_to_stats,
                            width=200,
                            height=50,
                            style=ft.ButtonStyle(
                                text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                            )
                        ),
                    ]
                )
            ]
        )

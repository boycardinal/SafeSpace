import flet as ft
import requests
from datetime import datetime
from utils.validation import validation
from utils.colors import customTextcolor2

class logWindow(ft.Container):
    def __init__(self, page: ft.Page, on_navigate=None):
        super().__init__()

        self.expand = True

        validator = validation()

        mood_field = ft.TextField(
            label="😊 What's your mood?",
            color=customTextcolor2,
            filled=True,
            fill_color="white"
        )
        log_field = ft.TextField(
            label="📝 Write your thoughts...",
            multiline=True,
            min_lines=10,
            max_lines=50,
            width=450,
            height=150,
            color=customTextcolor2,
            filled=True,
            fill_color="white"
        )

        def go_to_startup(e):
            page.route = "/startup"
            if on_navigate:
                on_navigate("/startup")

        validation_text = ft.Text("", color="red", size=12)

        def submit_entry(e):
            mood_valid = validator.is_valid_mood(mood_field.value)
            log_valid = validator.is_valid_log(log_field.value)
            if not mood_valid and not log_valid:
                validation_text.value = "Please enter your mood and journal entry."
            elif not mood_valid:
                validation_text.value = "Please enter your mood."
            elif not log_valid:
                validation_text.value = "Please enter your journal entry."
            else:
                # Get system date and time
                current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                # Send data to FastAPI backend
                data = {
                    "mood": mood_field.value,
                    "entry": log_field.value,
                    "date": current_date  # Send system date
                }
                try:
                    response = requests.post("http://localhost:8081/journals/", json=data)
                    if response.status_code == 200:
                        validation_text.value = "Entry submitted successfully!"
                        mood_field.value = ""
                        log_field.value = ""
                    else:
                        validation_text.value = f"Error: {response.text}"
                except Exception as ex:
                    validation_text.value = f"Failed to connect to the database"
            page.update()

        self.content = ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
            controls=[
                ft.Text("✨ Create a New Entry", color=customTextcolor2, size=32, weight=ft.FontWeight.BOLD),
                ft.Container(
                    bgcolor="white",
                    border_radius=15,
                    padding=25,
                    shadow=ft.BoxShadow(
                        blur_radius=10,
                        spread_radius=0,
                        color="#00000015",
                        offset=ft.Offset(0, 4)
                    ),
                    content=ft.Column(
                        spacing=15,
                        controls=[
                            mood_field,
                            log_field,
                            validation_text,
                            ft.Row(
                                alignment=ft.MainAxisAlignment.CENTER,
                                spacing=15,
                                controls=[
                                    ft.ElevatedButton(
                                        "✅ Submit Entry",
                                        on_click=submit_entry,
                                        width=150,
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
                    )
                )
            ]
        )

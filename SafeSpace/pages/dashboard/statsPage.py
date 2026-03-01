import flet as ft
import os
import time
from mplib.stats import plot_statistics
from utils.colors import customTextcolor2, pastelPink

class statsPage(ft.Container):
    def __init__(self, page: ft.Page, on_navigate=None):
        super().__init__()
        self.expand = True
        self.bgcolor = pastelPink

        def go_to_startup(e):
            page.route = "/startup"
            if on_navigate:
                on_navigate("/startup")

        # base path without extension; we'll append timestamps
        img_base = "statPics/logs_stats"

        # helper to (re)create the plot and return a fresh image control
        def make_image_control():
            timestamp = int(time.time() * 1000)
            path = f"{img_base}_{timestamp}.png"
            # remove any old generated images to avoid clutter
            dirn = os.path.dirname(path)
            if not os.path.isdir(dirn):
                os.makedirs(dirn, exist_ok=True)
            for f in os.listdir(dirn):
                if f.startswith(os.path.basename(img_base)) and f.endswith(".png") and f != os.path.basename(path):
                    try:
                        os.remove(os.path.join(dirn, f))
                    except Exception:
                        pass
            plot_statistics(output_path=path)
            if os.path.exists(path):
                return ft.Image(src=path, width=700, height=400, fit="contain")
            else:
                return ft.Text("No statistics available.", color="red", size=16)

        image_control = make_image_control()

        def refresh_stats(e):
            # make a completely new file so Flet will load it without caching
            timestamp = int(time.time() * 1000)
            new_path = f"{img_base}_{timestamp}.png"
            # clean up old images first
            dirn = os.path.dirname(new_path)
            if not os.path.isdir(dirn):
                os.makedirs(dirn, exist_ok=True)
            for f in os.listdir(dirn):
                if f.startswith(os.path.basename(img_base)) and f.endswith(".png") and not f.endswith(f"_{timestamp}.png"):
                    try:
                        os.remove(os.path.join(dirn, f))
                    except Exception:
                        pass
            plot_statistics(output_path=new_path)
            image_control.src = new_path
            image_control.update()
            page.update()

        # expose for external use/testing
        self.refresh_stats = refresh_stats


        inner_column = ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
            controls=[
                ft.Text("📊 Your Statistics", color=customTextcolor2, size=32, weight=ft.FontWeight.BOLD),
                ft.Container(
                    bgcolor="white",
                    border_radius=15,
                    padding=20,
                    shadow=ft.BoxShadow(
                        blur_radius=10,
                        spread_radius=0,
                        color="#00000020",
                        offset=ft.Offset(0, 4)
                    ),
                    content=ft.Column(
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=15,
                        controls=[
                            ft.Text("Logs per Month & Week", color=customTextcolor2, size=20, weight=ft.FontWeight.W_600),
                            image_control,
                        ]
                    )
                ),
                ft.Row(
                    spacing=20,
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.ElevatedButton(
                            "Refresh 🔄",
                            on_click=refresh_stats,
                            width=150,
                            style=ft.ButtonStyle(
                                text_style=ft.TextStyle(size=14, weight=ft.FontWeight.BOLD)
                            )
                        ),
                        ft.ElevatedButton(
                            "← Back",
                            on_click=go_to_startup,
                            width=150,
                            style=ft.ButtonStyle(
                                text_style=ft.TextStyle(size=14, weight=ft.FontWeight.BOLD)
                            )
                        ),
                    ],
                )
            ]
        )

        self.content = ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    content=inner_column,
                    width=900,
                    padding=20,
                )
            ],
        )
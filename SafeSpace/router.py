import flet as ft
from pages.authentication.startup import startup
from pages.dashboard.logWindow import logWindow 
from pages.dashboard.history import history 
from pages.dashboard.resources import resources
from pages.dashboard.statsPage import statsPage
from utils.colors import *

def views_handler(page, on_navigate=None):
    return {
        "/startup": ft.View(route="/startup", bgcolor=pastelPink, controls=[startup(page, on_navigate)]),
        "/logWindow": ft.View(route="/logWindow", bgcolor=pastelPink, controls=[logWindow(page, on_navigate)]),
        "/history": ft.View(route="/history", bgcolor=pastelPink, controls=[history(page, on_navigate)]),
        "/resources": ft.View(route="/resources", bgcolor=pastelPink, controls=[resources(page, on_navigate)]),
        "/statsPage": ft.View(route="/statsPage", bgcolor=pastelPink, controls=[statsPage(page, on_navigate)]),
    }

import flet as ft
from router import views_handler

def main(page: ft.Page):
    page.window_resizable = False
    page.title = "Welcome to Safe Space!"

    def update_view_for_route(route):
        """Update the view based on the route."""
        print(f"Updating view for route: {route}")
        try:
            views = views_handler(page, on_navigate=update_view_for_route)
            if route in views:
                page.views.clear()
                page.views.append(views[route])
                page.update()
                print(f"View updated successfully for route: {route}")
            else:
                print(f"Route {route} not found in views")
        except Exception as e:
            print(f"Error updating view: {e}")
            import traceback
            traceback.print_exc()

    def route_change(route):
        print(f"on_route_change triggered, route: {page.route}")
        update_view_for_route(page.route)

    page.on_route_change = route_change
    
    # Initialize with startup view
    try:
        print("Initializing with startup view")
        update_view_for_route("/startup")
        page.route = "/startup"
        print("Startup view initialized")
    except Exception as e:
        print(f"Error initializing view: {e}")
        import traceback
        traceback.print_exc()

# Modern way to run a desktop window
ft.run(main, view=ft.AppView.FLET_APP)
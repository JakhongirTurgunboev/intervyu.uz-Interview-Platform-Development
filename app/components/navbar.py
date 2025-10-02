import reflex as rx
from app.states.auth_state import AuthState


def navbar() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.a(
                rx.el.div(
                    rx.icon(tag="activity", class_name="h-6 w-6"),
                    rx.el.span("Suhbat.uz", class_name="font-semibold"),
                    class_name="flex items-center gap-2",
                ),
                href="/",
            ),
            rx.cond(
                AuthState.is_authenticated,
                rx.el.div(
                    rx.el.button(
                        "Log Out",
                        on_click=AuthState.logout,
                        class_name="px-4 py-2 text-sm font-medium text-gray-700 bg-gray-100 rounded-lg hover:bg-gray-200",
                    ),
                    class_name="flex items-center gap-4",
                ),
                rx.el.div(
                    rx.el.a(
                        "Login",
                        href="/login",
                        class_name="px-4 py-2 text-sm font-medium text-gray-700 bg-gray-100 rounded-lg hover:bg-gray-200",
                    ),
                    rx.el.a(
                        "Sign Up",
                        href="/register",
                        class_name="px-4 py-2 text-sm font-medium text-white bg-blue-600 rounded-lg hover:bg-blue-700",
                    ),
                    class_name="flex items-center gap-4",
                ),
            ),
            class_name="container mx-auto flex items-center justify-between p-4",
        ),
        class_name="bg-white border-b border-gray-200 sticky top-0 z-50 h-[80px]",
    )
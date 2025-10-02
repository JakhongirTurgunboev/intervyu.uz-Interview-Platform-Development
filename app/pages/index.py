import reflex as rx
from app.states.auth_state import AuthState
from app.components.navbar import navbar


def index() -> rx.Component:
    return rx.el.div(
        navbar(),
        rx.el.main(
            rx.cond(
                AuthState.is_authenticated,
                rx.el.div(
                    rx.el.h1("Welcome to Suhbat.uz", class_name="text-4xl font-bold"),
                    rx.el.p("You are logged in.", class_name="mt-4 text-lg"),
                    class_name="container mx-auto p-8 text-center",
                ),
                rx.el.div(
                    rx.el.h1(
                        "Practice interviews with experts.",
                        class_name="text-5xl font-bold tracking-tight",
                    ),
                    rx.el.p(
                        "Get ready for your dream job by practicing with industry professionals.",
                        class_name="mt-6 text-lg text-gray-600",
                    ),
                    rx.el.div(
                        rx.el.a(
                            "Get Started",
                            href="/register",
                            class_name="px-8 py-3 text-lg font-medium text-white bg-blue-600 rounded-lg hover:bg-blue-700",
                        ),
                        class_name="mt-10",
                    ),
                    class_name="container mx-auto p-8 text-center",
                ),
            )
        ),
        class_name="font-['Inter']",
    )
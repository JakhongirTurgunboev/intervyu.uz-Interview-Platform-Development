import reflex as rx
from app.states.auth_state import AuthState
from app.components.navbar import navbar


def register_page() -> rx.Component:
    return rx.el.div(
        navbar(),
        rx.el.main(
            rx.el.div(
                rx.el.h1(
                    "Create an Account",
                    class_name="text-3xl font-bold mb-6 text-center",
                ),
                rx.el.form(
                    rx.el.div(
                        rx.el.label("Full Name", class_name="text-sm font-medium"),
                        rx.el.input(
                            name="full_name",
                            placeholder="Enter your full name",
                            class_name="w-full p-2 border rounded-md mt-1",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.label("Email", class_name="text-sm font-medium"),
                        rx.el.input(
                            name="email",
                            type="email",
                            placeholder="Enter your email",
                            class_name="w-full p-2 border rounded-md mt-1",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.label("Password", class_name="text-sm font-medium"),
                        rx.el.input(
                            name="password",
                            type="password",
                            placeholder="Enter your password",
                            class_name="w-full p-2 border rounded-md mt-1",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.label("I am an...", class_name="text-sm font-medium"),
                        rx.el.select(
                            rx.el.option("Interviewee", value="interviewee"),
                            rx.el.option("Expert", value="expert"),
                            name="role",
                            class_name="w-full p-2 border rounded-md mt-1",
                            default_value="interviewee",
                        ),
                        class_name="mb-6",
                    ),
                    rx.cond(
                        AuthState.error_message != "",
                        rx.el.div(
                            AuthState.error_message,
                            class_name="text-red-500 text-sm mb-4",
                        ),
                        rx.fragment(),
                    ),
                    rx.el.button(
                        "Sign Up",
                        type="submit",
                        disabled=AuthState.is_loading,
                        class_name="w-full bg-blue-600 text-white p-2 rounded-md hover:bg-blue-700 disabled:bg-gray-400",
                    ),
                    on_submit=AuthState.register,
                    reset_on_submit=True,
                    class_name="w-full max-w-md",
                ),
                class_name="flex flex-col items-center justify-center min-h-[calc(100vh-80px)] px-4",
            ),
            class_name="bg-gray-50",
        ),
        class_name="font-['Inter']",
    )
import reflex as rx
from sqlalchemy.orm import Session
from contextlib import contextmanager
from app.models import User
from app.db import SessionLocal, Base, engine
import bcrypt
from typing import Generator


class AuthState(rx.State):
    token: str = rx.LocalStorage("")
    error_message: str = ""
    is_loading: bool = False

    @rx.var
    def is_authenticated(self) -> bool:
        return self.token != ""

    @contextmanager
    def _get_db_session(self) -> Generator[Session, None, None]:
        db = SessionLocal()
        try:
            yield db
        finally:
            db.close()

    @rx.event
    def register(self, form_data: dict):
        self.error_message = ""
        self.is_loading = True
        yield
        email = form_data.get("email")
        password = form_data.get("password")
        full_name = form_data.get("full_name")
        role = form_data.get("role", "interviewee")
        if not email or not password or (not full_name):
            self.error_message = "All fields are required."
            self.is_loading = False
            return
        with self._get_db_session() as db:
            if db.query(User).filter(User.email == email).first():
                self.error_message = "User with this email already exists."
                self.is_loading = False
                return
            new_user = User(email=email, full_name=full_name, role=role)
            new_user.set_password(password)
            db.add(new_user)
            db.commit()
        self.is_loading = False
        yield
        return rx.redirect("/login")

    @rx.event
    def login(self, form_data: dict):
        self.error_message = ""
        self.is_loading = True
        yield
        email = form_data.get("email")
        password = form_data.get("password")
        if not email or not password:
            self.error_message = "Email and password are required."
            self.is_loading = False
            return
        with self._get_db_session() as db:
            user = db.query(User).filter(User.email == email).first()
            if user and user.check_password(password):
                self.token = f"token_for_{user.email}"
                self.is_loading = False
                yield
                return rx.redirect("/")
            else:
                self.error_message = "Invalid email or password."
                self.is_loading = False
                yield

    @rx.event
    def logout(self):
        self.token = ""
        return rx.redirect("/login")
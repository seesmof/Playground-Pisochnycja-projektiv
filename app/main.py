from dataclasses import dataclass
from uuid import uuid4

from altair import value
from nicegui import ui


@dataclass
class Name:
    id: str | int
    value: str


names: list[Name] = [Name(id=str(uuid4()), value="Микита")]


def add_new_name():
    names.append(Name(id=str(uuid4()), value=name_input.value))


def handle_name_change(name: Name):
    looked_for_name = next(n for n in names if n.id == name.id)
    looked_for_name.value = name.value


with ui.row().classes("w-full flex"):
    name_input = ui.input(label="Ім'я користувача")
    ui.button(text="Додати", on_click=add_new_name)


@ui.refreshable
def list_names():
    for name in names:
        ui.input(value=name.value, on_change=lambda n=name: handle_name_change(n))


list_names()

ui.run(favicon="📃", title="Імена")

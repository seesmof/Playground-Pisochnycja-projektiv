from nicegui.elements.input import Input
from peewee import SqliteDatabase, Model, CharField
from nicegui import ui

db = SqliteDatabase("names.db")


class BaseModel(Model):
    class Meta:
        database = db


class Name(BaseModel):
    content = CharField()


def init_db():
    db.connect()
    db.create_tables([Name])


def add_new_user(name: Input):
    Name.create(content=name.value)


@ui.refreshable
def new_user_ui():
    with ui.row().classes("flex flex-row gap-1 w-full"):
        new_name = ui.input(
            label="Ім'я користувача", placeholder="Ваше ім'я користувача..."
        ).classes("flex-1")
        create_button = ui.button(
            text="Додати", on_click=lambda name=new_name: add_new_user(name)
        )


@ui.refreshable
def list_users_ui():
    names = Name.select()
    for name in names:
        ui.label(text=name.content)


def main():
    init_db()

    new_user_ui()
    list_users_ui()

    ui.run(title="Менеджер імен", favicon="📃")


main()

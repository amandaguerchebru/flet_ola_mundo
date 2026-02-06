import flet as ft

def main(page: ft.Page):
    page.add(
        ft.Text(value="Nome: Amanda"),
        ft.ElevatedButton('Clique Aqui')
    )

ft.run(main)
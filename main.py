import flet as ft

def main(page: ft.Page):
    page.title = "Meu primeiro App Flet"
    page.bgcolor = "#8ec6fa"
    #ALINHAMENTO DA PÁGINA VERTICAL NO CENTRO:
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    #CROSS E MAIN PEGAM O EIXO DA TELA:
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.add(
        ft.Text(value="Nome: Amanda"),
        ft.ElevatedButton('Clique Aqui')
    )

ft.run(main)
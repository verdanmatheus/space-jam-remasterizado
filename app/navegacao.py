"""Menu do site, definido uma vez só.

O menu do topo (templates/componentes/menu.html) e o mapa do rodapé
(templates/componentes/rodape.html) são montados a partir desta lista.
Para mudar um item do menu, mude aqui.
"""
from dataclasses import dataclass, field

from flask import request


@dataclass
class Link:
    """Um item do drop-down. Sem endpoint, aponta para a página do item do menu."""

    texto: str
    ancora: str = ""      # a seção da página (o que vem depois do #)
    endpoint: str = ""    # outra rota, quando o link não é uma seção da página


@dataclass
class ItemMenu:
    titulo: str
    endpoint: str
    original: str = ""                    # nome da seção no site de 1996
    secoes: list[Link] = field(default_factory=list)
    no_rodape: bool = True                # aparece no mapa do site do rodapé


MENU = [
    ItemMenu("Início", "paginas.inicio", no_rodape=False),
    ItemMenu("O Filme", "paginas.filme", "Jam Central", [
        Link("Notas de Produção", "producao"),
        Link("Os Cineastas", "cineastas"),
        Link("Trailer", "trailer"),
        Link("Fotos do Filme", "fotos"),
    ]),
    ItemMenu("Elenco", "elenco.index", "The Lineup", [
        Link("Looney Tunes", "looney-tunes"),
        Link("Jogadores da NBA", "jogadores"),
        Link("Atores", "atores"),
        Link("Os Vilões", "viloes"),
    ]),
    ItemMenu("Bastidores", "paginas.bastidores", "Behind the Jam", [
        Link("Criação dos Personagens", "personagens"),
        Link("Esboços da Animação", "esbocos"),
        Link("Imagens do Set", "making-of"),
        Link("Notas Técnicas", "tecnica"),
    ]),
    ItemMenu("Trilha Sonora", "trilha.index", "Lunar Tunes", [
        Link("As Músicas", "faixas"),
        Link("Artistas em Destaque", "destaques"),
        Link("Vote na Favorita", "votacao"),
        Link("Frases do Filme", "frases"),
    ]),
    ItemMenu("Jogos", "jogos.index", "Junior Jam", [
        Link("Quiz dos Looney Tunes", endpoint="jogos.quiz"),
        Link("Ranking do Quiz", endpoint="jogos.ranking"),
        Link("Match the Monstars", "monstars"),
        Link("Dicas de Basquete", "dicas"),
        Link("Livro de Colorir", "colorir"),
    ]),
    ItemMenu("Mural", "mural.index", "Mural dos Fãs", [
        Link("Escrever um recado", "escrever"),
        Link("Ler os recados", "recados"),
        Link("Coisas Legais para Ver", "fotos"),
    ]),
]


def item_ativo(item: ItemMenu) -> bool:
    """O item fica marcado quando a página atual é dele.

    Nas áreas com várias rotas (elenco, jogos...), qualquer rota da área marca
    o item. As páginas do blueprint "paginas" são itens diferentes do menu.
    """
    if request.endpoint == item.endpoint:
        return True
    area = item.endpoint.split(".")[0]
    return area != "paginas" and request.blueprint == area

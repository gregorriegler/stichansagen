from html import escape

DRAN = '<span class="dran">█</span>'


def cell_html(cell):
    if cell == "":
        return ""
    tricks, _, points = cell.partition(":")
    tricks = tricks.replace("/", " / ").replace("?", DRAN)
    html = '<span class="tricks">' + tricks + '</span>'
    if points:
        kind = "wrong" if points.startswith("-") else "correct"
        html += '<span class="points ' + kind + '">' + points + '</span>'
    return wrap(html)


def wrap(html):
    return '<div class="cell">' + html + '</div>'


def table_html(game):
    rows = game.body()
    played = rows[:-1]
    totals = rows[-1][1:]
    current = None if game.is_over() else len(played) - 1
    html = '<table style="--rounds:' + str(len(game.rounds)) + '">'
    html += '<thead><tr>' + ''.join('<th>' + escape(str(h)) + '</th>' for h in game.headers()) + '</tr></thead>'
    html += '<tbody>'
    for idx, round in enumerate(game.rounds):
        if idx < len(played):
            kind = "current" if idx == current else "played"
            cells = [cell_html(cell) for cell in played[idx][1:]]
        else:
            kind = "future"
            cells = [""] * len(game.players)
        html += row_html(kind, str(round), cells)
    html += '</tbody>'
    html += '<tfoot><tr><td>Σ</td>' + ''.join(total_html(game, player, total) for player, total in zip(game.players, totals)) + '</tr></tfoot>'
    return html + '</table>'


def row_html(kind, label, cells):
    return '<tr class="' + kind + '"><td>' + label + '</td>' + ''.join('<td>' + cell + '</td>' for cell in cells) + '</tr>'


def total_html(game, player, total):
    leaders = game.leading_players()
    if player in leaders and len(leaders) < len(game.players):
        return '<td class="lead">' + total + '</td>'
    return '<td>' + total + '</td>'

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


def total_html(total):
    return wrap('<span class="points total">' + total + '</span>')


def wrap(html):
    return '<div class="cell">' + html + '</div>'

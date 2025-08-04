#Belajar Keyword Argument List

def create_html(tag, text, href=""):
    html = f"<{tag} href='{href}'>{text}</{tag}>"
    return html

html = create_html("p", "Hello Python")
print(html)
html = create_html("a", "Ini Link", href="www.google.com")
print(html)

# <a href="">Ini Link</A>


def create_html(tag, text, **attributes):
    html = f"<{tag}"

    for key, value in attributes.items():
        html = html + f" {key}=' {value}>"

    html = html + f">{text}</{tag}>"
    return html

html = create_html("p", "Hello Python", style="paragraf")
print(html)
html = create_html("a", "Ini Link", href="www.google.com", style="Link")
print(html)
html = create_html("div", "Ini Div", style="Contoh")
print(html)


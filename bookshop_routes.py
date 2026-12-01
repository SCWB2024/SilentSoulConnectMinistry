from flask import render_template


BOOKS = [
    {
        "title": "Sabrina’s Bajan Fruit Adventure",
        "subtitle": "ABC Coloring & Early Hand Signs — Deaf Roots of Barbados",
        "author": "SCWB Global Impact",
        "ages": "3–6",
        "description": (
            "Discover Caribbean fruits with Sabrina. Children can colour, "
            "learn fruit names, and practise the American Sign Language "
            "(ASL) alphabet."
        ),
        "cover": "img/bookshop/Sabrina1.jpg",
        "cover_alt": (
            "Sabrina wears a hearing aid and holds a slice of watermelon, "
            "surrounded by colourful fruits."
        ),
        "purchase_url": "https://a.co/d/6I55zOd",
        "sample_url": "https://read.amazon.com/sample/B0G8HXNJ3H?clientId=share",
    },

    {
        "title": "Sabrina’s Fruit Adventure",
        "subtitle": "ABC Colouring & Early ASL",
        "author": "SCWB Global",
        "ages": "3+",
        "description": (
            "Explore Caribbean fruits and the ABCs with Sabrina. "
            "Colour big pictures, try playful activities, and discover "
            "the American Sign Language (ASL) alphabet."
        ),
        "cover": "img/bookshop/sabrina-fruit-adventure.png",
        "cover_alt": (
            "Sabrina wears a hearing aid and shares a basket of tropical "
            "fruit with two friends on a beach."
        ),
        "purchase_url": "https://a.co/d/0i8p9mHe",
        "sample_url": None,
    },
    {
        "title": "Sabrina’s Magical Colour Garden",
        "subtitle": "Book 1 · A Colouring Adventure with ASL Signs",
        "author": "SCWB Global",
        "ages": "3–6",
        "description": (
            "Explore 12 colours in Sabrina’s garden. Practise colour "
            "signs and fingerspelling as you work through the activities."
        ),
        "cover": "img/bookshop/sabrina-colour-garden.png",
        "cover_alt": (
            "Sabrina and a friend sit in a garden with flowers, butterflies, "
            "a cat, and a rabbit."
        ),
        "purchase_url": "https://a.co/d/06MXRoo2",
        "sample_url": None,
    },
    {
        "title": "Sabrina’s Shape Town Mix-Up",
        "subtitle": "Book 2 · A Shape, Colour and ASL Adventure",
        "author": "SCWB Global",
        "ages": "3–6",
        "description": (
            "Ten shapes are out of place. Help Sabrina and her friends "
            "find where they belong, then discover an ASL sign on each "
            "reveal page."
        ),
        "cover": "img/bookshop/sabrina-shape-town.png",
        "cover_alt": (
            "Sabrina and three friends explore a colourful town with a "
            "clock, a kite, and a star above the playground."
        ),
        "purchase_url": "https://a.co/d/04bF0xgm",
        "sample_url": None,
    },
]


def bookshop():
    return render_template("pages/bookshop.html", books=BOOKS)
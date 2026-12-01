
MENU = {

    # 1. BIRYANI ITEMS
    "chicken dum biryani": {"price": 280, "veg": False, "spicy": 3},
    "special chicken biryani": {"price": 320, "veg": False, "spicy": 3},
    "mutton dum biryani": {"price": 380, "veg": False, "spicy": 3},
    "mutton keema biryani": {"price": 400, "veg": False, "spicy": 3},
    "chicken fry piece biryani": {"price": 300, "veg": False, "spicy": 4},
    "chicken tikka biryani": {"price": 330, "veg": False, "spicy": 3},
    "egg biryani": {"price": 200, "veg": False, "spicy": 2},
    "veg dum biryani": {"price": 220, "veg": True, "spicy": 2},
    "paneer biryani": {"price": 250, "veg": True, "spicy": 2},

    # 2. STARTERS
    "chicken 65": {"price": 240, "veg": False, "spicy": 4},
    "chicken manchurian": {"price": 250, "veg": False, "spicy": 3},
    "chilli chicken": {"price": 260, "veg": False, "spicy": 4},
    "pepper chicken": {"price": 280, "veg": False, "spicy": 4},
    "chicken majestic": {"price": 280, "veg": False, "spicy": 3},
    "crispy corn": {"price": 180, "veg": True, "spicy": 2},
    "paneer 65": {"price": 220, "veg": True, "spicy": 3},
    "chilli paneer": {"price": 230, "veg": True, "spicy": 3},

    # 3. KABABS
    "chicken seekh kabab": {"price": 280, "veg": False, "spicy": 3},
    "chicken reshmi kabab": {"price": 300, "veg": False, "spicy": 2},
    "chicken malai kabab": {"price": 320, "veg": False, "spicy": 2},
    "chicken tangdi kabab": {"price": 340, "veg": False, "spicy": 3},
    "chicken tikka": {"price": 280, "veg": False, "spicy": 3},
    "mutton seekh kabab": {"price": 350, "veg": False, "spicy": 3},
    "hara bhara kabab": {"price": 200, "veg": True, "spicy": 2},

    # 4. IRANI CHAI
    "irani chai": {"price": 30, "veg": True, "spicy": 0},
    "special irani chai": {"price": 40, "veg": True, "spicy": 0},
    "saffron chai": {"price": 50, "veg": True, "spicy": 0},
    "ginger chai": {"price": 25, "veg": True, "spicy": 0},
    "osmania biscuit": {"price": 30, "veg": True, "spicy": 0},
    "bun maska": {"price": 50, "veg": True, "spicy": 0},

    # 5. DESSERTS
    "double ka meetha": {"price": 100, "veg": True, "spicy": 0},
    "qubani ka meetha": {"price": 120, "veg": True, "spicy": 0},
    "shahi tukda": {"price": 110, "veg": True, "spicy": 0},
    "kheer": {"price": 80, "veg": True, "spicy": 0},
    "gulab jamun": {"price": 70, "veg": True, "spicy": 0},
    "kadaif": {"price": 150, "veg": True, "spicy": 0},
    "falooda": {"price": 120, "veg": True, "spicy": 0},

    # 6. BEVERAGES
    "water bottle": {"price": 20, "veg": True, "spicy": 0},
    "soft drink": {"price": 40, "veg": True, "spicy": 0},
    "fresh lime soda": {"price": 60, "veg": True, "spicy": 0},
    "sweet lassi": {"price": 80, "veg": True, "spicy": 0},
    "mango lassi": {"price": 100, "veg": True, "spicy": 0},
    "badam milk": {"price": 70, "veg": True, "spicy": 0},
    "cold coffee": {"price": 100, "veg": True, "spicy": 0},
    "lemon juice": {"price": 50, "veg": True, "spicy": 0}
}

COUPONS = {
    "FIRST50": {"type": "flat", "value": 50, "min_order": 300},
    "WELCOME100": {"type": "flat", "value": 100, "min_order": 599},
    "BIRYANI20": {"type": "percentage", "value": 20, "min_order": 400},
    "SAVE10": {"type": "percentage", "value": 10, "min_order": 200},
    "MEGA150": {"type": "flat", "value": 150, "min_order": 999},
    "FOODIE25": {"type": "percentage", "value": 25, "min_order": 799},
    "CHAI20": {"type": "flat", "value": 20, "min_order": 100},
    "WEEKEND50": {"type": "flat", "value": 50, "min_order": 500},
    "SPECIAL15": {"type": "percentage", "value": 15, "min_order": 300},
    "HYD100": {"type": "flat", "value": 100, "min_order": 699}
}
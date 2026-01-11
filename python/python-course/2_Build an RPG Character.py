def create_character(name, strength, intelligence, charisma):
    if not isinstance(name, str):
        return "The character name should be a string."
    if len(name) > 10:
        return "The character name is too long."
    if " " in name:
        return("The character name should not contain spaces.")
    if not isinstance(strength, int) or not isinstance(intelligence, int) or not isinstance(charisma, int):
        return "All stats should be integers."
    if strength < 1 or intelligence < 1 or charisma < 1:
        return "All stats should be no less than 1."
    if strength > 4 or intelligence > 4 or charisma > 4:
        return "All stats should be no more than 4."
    total_point = strength + intelligence + charisma
    if total_point != 7:
        return "The character should start with 7 points."


create_character('a',"b", "c", "d")

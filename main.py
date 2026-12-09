from pyscript import document


def candidate_checker(event):
    club_members = {
        "tim curry",
        "hayley williams",
        "alan cumming",
        "frank iero",
        "ray toro",
        "ninajirachi",
        "mikey way",
        "sheldon cooper",
        "billy sparks",
        "missy cooper",
        "jane remover",
        "gerard way",
        "vic fuentes",
        "underscores",
    }

    first_name = document.querySelector("#first_name").value.strip()
    last_name = document.querySelector("#last_name").value.strip()
    candidate = " ".join(part for part in (first_name, last_name) if part)

    if not candidate:
        message = "Please enter your first and last name."
    elif candidate.lower() in club_members:
        message = f"Congratulations {candidate}! You are now part of the Music club."
    else:
        message = f"Sorry {candidate}, your name is not on the list."

    document.querySelector("#result").textContent = message


def result_checker(event):
    grade7 = {"Tim Curry", "Hayley Williams", "Alan Cumming"}
    grade8 = {"Frank Iero", "Ray Toro", "Ninajirachi", "Mikey Way"}
    grade9 = {"Sheldon Cooper", "Billy Sparks", "Missy Cooper"}
    grade10 = {
        "Jane Remover",
        "Gerard Way",
        "Vic Fuentes",
        "underscores",
    }

    first_name = document.querySelector("#first_name").value.strip()
    last_name = document.querySelector("#last_name").value.strip()
    new_member = " ".join(part for part in (first_name, last_name) if part)

    all_members = grade7 | grade8 | grade9 | grade10
    if new_member:
        all_members = all_members | {new_member}

    output = document.querySelector("#output")
    members_list = "\n".join(sorted(all_members))
    output.textContent = f"All members:\n{members_list}\nTotal members: {len(all_members)}"

# Skills test - 2nd Quarter

non_metals = {
    "H": ("Hydrogen", "1", "1.008"),
    "O": ("Oxygen", "8", "15.999"),
    "Ne": ("Neon", "10", "20.180"),
    "Xe": ("Xenon", "54", "131.29"),
}


def element_checker(event):
    result_element = document.querySelector("#result")
    result_element.innerHTML = ""

    entered_symbol = document.querySelector("#element_name").value.strip()
    symbol = entered_symbol[:1].upper() + entered_symbol[1:].lower()

    if not symbol:
        result_element.innerHTML = "<b>Please enter an element symbol.</b>"
    elif symbol in non_metals:
        element_name, atomic_number, atomic_mass = non_metals[symbol]
        result_element.innerHTML = f"""
        <b>Element:</b> {element_name}<br>
        <b>Symbol:</b> {symbol}<br>
        <b>Atomic Number:</b> {atomic_number}<br>
        <b>Atomic Mass:</b> {atomic_mass}
        """
    else:
        result_element.innerHTML = "<b>Element not found</b>"
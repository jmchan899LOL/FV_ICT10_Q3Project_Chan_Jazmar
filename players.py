from js import document
from pyscript import display

def show_players(event):
    players = [
        "Michael, Balagat",
        "Miko, Bernardo",
        "Carriena, Caguiron",
        "Lorenzo, Calida",
        "Jazmar, Chan",
        "Rohann, Cruz",
        "Antonio, David",
        "Uno, De Guzman",
        "Nia, De Guzman",
        "Annika, Francisco",
        "Navjot, Kaur",
        "Heleina, Laconsay",
        "Khen, Lepasana",
        "Liam, Lopez",
        "Mohammad, Lucman",
        "Caleb, Malapitan",
        "Samantha, Manahan",
        "Elyze, Manuel",
        "Matthew, Mendoza",
        "Coby, Palafox",
        "Alfiona, Ramirez",
        "Izeck, Reynoso",
        "Cas, Santos",
        "Rafaela, Santos",
        "Kelsey, Tolentino",
        "Sasha, Toribio",
        "David, Valdez",
    ]

    player_list = document.getElementById("players")
    player_list.innerHTML = ""

    for name in players:
        li = document.createElement("li")
        li.innerText = name
        player_list.appendChild(li) 
        # this shows the list of players in the players.html file when the "Show Players" button is clicked. It creates a list item for each player and appends it to the unordered list with the id "players".
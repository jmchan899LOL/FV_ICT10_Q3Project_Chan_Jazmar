from pyscript import document

def checkTeam(event):
    registered = document.querySelector('input[name="registered"]:checked')
    medical = document.querySelector('input[name="medical"]:checked')
    grade = document.getElementById("grade").value
    section = document.getElementById("section").value
    output = document.getElementById("output")
    teamImage = document.getElementById("teamImage")

    # start with empty image
    teamImage.src = ""

    # check missing inputs, if there are any, it shows a message asking to answer all questions
    if registered is None or medical is None or grade == "" or section == "":
        output.innerText = "Please answer all questions."
    else:
       # check if the student is eligible to join the intramurals, if not, it gives intructions on how to be eligible
        if registered.value == "no":
            output.innerText = " Please register online to join the Intramurals by going to the school's official website and answering the form to participate."
        elif medical.value == "no":
            output.innerText = " Please secure a medical clearance by consulting a doctor."
        else:
            # For Grades 11-12, the team assignment is based on specific sections, while for Grades 7-10, the team assignment is based on a combination of grade and section. Each team has a corresponding mascot image that will be displayed upon selection.
            if grade == "11" and section == "Luna":
                team = "Yellow Tigers"
                image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952229532110868/YELLOW.png?ex=69a6a1c6&is=69a55046&hm=d59d5b23032fe90e1c7702d19b305c3ae4a38c745c6279c55bb46f47a07c81b9&"
            elif grade == "11" and section == "Amorsolo":
                team = "Green Hornets"
                image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952229851009065/GREEN.png?ex=69a6a1c6&is=69a55046&hm=dd4ff69ef99014bf0176a4c6d795beba1b1d36e89881e6872216e768beb9abee&"
            elif grade == "12" and section == "Tino":
                team = "Red Bulldogs"
                image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952230425497712/RED.png?ex=69a6a1c6&is=69a55046&hm=9154bfa4382873e543c46e56de1252abbf1103c8beff7a2afcac5532a1994b72&"
            elif grade == "12" and section == "Jose":
                team = "Blue Bears"
                image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952229288837230/BLUE.png?ex=69a6a1c6&is=69a55046&hm=715a46b97d615d2eff5486a938ca135867a02077ac628549aa420bd0231558d6&"
            # Grades 7-10 
            elif grade == "7":
                if section == "Ruby":
                    team = "Yellow Tigers"
                    image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952229532110868/YELLOW.png?ex=69a6a1c6&is=69a55046&hm=d59d5b23032fe90e1c7702d19b305c3ae4a38c745c6279c55bb46f47a07c81b9&"
                elif section == "Sapphire":
                    team = "Red Bulldogs"
                    image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952230425497712/RED.png?ex=69a6a1c6&is=69a55046&hm=9154bfa4382873e543c46e56de1252abbf1103c8beff7a2afcac5532a1994b72&"
                elif section == "Emerald":
                    team = "Blue Bears"
                    image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952229288837230/BLUE.png?ex=69a6a1c6&is=69a55046&hm=715a46b97d615d2eff5486a938ca135867a02077ac628549aa420bd0231558d6&"
                elif section == "Topaz":
                    team = "Green Hornets"
                    image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952229851009065/GREEN.png?ex=69a6a1c6&is=69a55046&hm=dd4ff69ef99014bf0176a4c6d795beba1b1d36e89881e6872216e768beb9abee&"
            elif grade == "8":
                if section == "Ruby":
                    team = "Red Bulldogs"
                    image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952230425497712/RED.png?ex=69a6a1c6&is=69a55046&hm=9154bfa4382873e543c46e56de1252abbf1103c8beff7a2afcac5532a1994b72&"
                elif section == "Sapphire":
                    team = "Green Hornets"
                    image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952229851009065/GREEN.png?ex=69a6a1c6&is=69a55046&hm=dd4ff69ef99014bf0176a4c6d795beba1b1d36e89881e6872216e768beb9abee&"
                elif section == "Emerald":
                    team = "Yellow Tigers"
                    image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952229532110868/YELLOW.png?ex=69a6a1c6&is=69a55046&hm=d59d5b23032fe90e1c7702d19b305c3ae4a38c745c6279c55bb46f47a07c81b9&"
                elif section == "Topaz":
                    team = "Blue Bears"
                    image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952229288837230/BLUE.png?ex=69a6a1c6&is=69a55046&hm=715a46b97d615d2eff5486a938ca135867a02077ac628549aa420bd0231558d6&"
            elif grade == "9":
                if section == "Ruby":
                    team = "Blue Bears"
                    image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952229288837230/BLUE.png?ex=69a6a1c6&is=69a55046&hm=715a46b97d615d2eff5486a938ca135867a02077ac628549aa420bd0231558d6&"
                elif section == "Sapphire":
                    team = "Yellow Tigers"
                    image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952229532110868/YELLOW.png?ex=69a6a1c6&is=69a55046&hm=d59d5b23032fe90e1c7702d19b305c3ae4a38c745c6279c55bb46f47a07c81b9&"
                elif section == "Emerald":
                    team = "Green Hornets"
                    image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952229851009065/GREEN.png?ex=69a6a1c6&is=69a55046&hm=dd4ff69ef99014bf0176a4c6d795beba1b1d36e89881e6872216e768beb9abee&"
                elif section == "Topaz":
                    team = "Red Bulldogs"
                    image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952230425497712/RED.png?ex=69a6a1c6&is=69a55046&hm=9154bfa4382873e543c46e56de1252abbf1103c8beff7a2afcac5532a1994b72&"
            elif grade == "10":
                if section == "Ruby":
                    team = "Green Hornets"
                    image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952229851009065/GREEN.png?ex=69a6a1c6&is=69a55046&hm=dd4ff69ef99014bf0176a4c6d795beba1b1d36e89881e6872216e768beb9abee&"
                elif section == "Sapphire":
                    team = "Yellow Tigers"
                    image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952229532110868/YELLOW.png?ex=69a6a1c6&is=69a55046&hm=d59d5b23032fe90e1c7702d19b305c3ae4a38c745c6279c55bb46f47a07c81b9&"
                elif section == "Emerald":
                    team = "Red Bulldogs"
                    image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952230425497712/RED.png?ex=69a6a1c6&is=69a55046&hm=9154bfa4382873e543c46e56de1252abbf1103c8beff7a2afcac5532a1994b72&"
                elif section == "Topaz":
                    team = "Blue Bears"
                    image_url = "https://cdn.discordapp.com/attachments/1477806076383596625/1477952229288837230/BLUE.png?ex=69a6a1c6&is=69a55046&hm=715a46b97d615d2eff5486a938ca135867a02077ac628549aa420bd0231558d6&"
            else:
                team = "Unknown Team"
                image_url = ""

            # show message and team mascot
            output.innerText = f"Congratulations! You are part of the {team} "
            teamImage.src = image_url

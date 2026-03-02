from pyscript import document

def signin(event):
    # When clicked, this function will run and check the username and password

    def has_letter(text):
        # Checks if the password has at least one letter
        for ch in text:
            if ch.isalpha():
                return True
        return False

    def has_number(text):
        # Checks if the password has at least one number
        for ch in text:
            if ch.isdigit():
                return True
        return False

    def verify_account(username, password):
        # This checks if username and password follow the rules

        if len(username) < 7:
            return "Username must be at least 7 characters long."

        if len(password) < 10:
            return "Password must be at least 10 characters long."

        if not has_letter(password):
            return "Password must contain at least one letter."

        if not has_number(password):
            return "Password must contain at least one number."

        # If everything is correct
        return "Username and password are valid!"

    def sign():
        # Gets the values from the input boxes
        username = document.getElementById("username").value
        password = document.getElementById("password").value

        # Sends them to the verifier
        message = verify_account(username, password)

        # Displays the result on the webpage
        document.getElementById("output").innerText = message

    sign()  # Calls the sign() function so everything actually runs

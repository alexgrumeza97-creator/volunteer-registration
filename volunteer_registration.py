class VolunteerRegistration:

    def register(self, name, email):

        if not name.strip() or name.lower() == "blank":
            return "Name is required"

        if "@" not in email:
            return "Invalid email address"

        return "Registration successful"
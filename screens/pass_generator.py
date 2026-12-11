
import customtkinter as ctk
import secrets
import string


#Password generator function
def create_generator_screen(app, return_to_dashboard):

    #Create the main password generator container
    generator_frame = ctk.CTkFrame(
        app,
        fg_color="#111315",
        corner_radius=0
    )

    #Function to generate a password
    def generate_password():

        #Retrieve the selected password length
        try:
            password_length = int(length_entry.get())

        except ValueError:
            message_label.configure(
                text="Please enter a valid password length.",
                text_color="#E57373"
            )
            return

        #Check that the password length is within the allowed range
        if password_length < 8 or password_length > 64:

            message_label.configure(
                text="Password length must be between 8 and 64.",
                text_color="#E57373"
            )
            return

        #Create an empty list of selected character groups
        character_groups = []

        #Add uppercase letters if selected
        if uppercase_checkbox.get():
            character_groups.append(string.ascii_uppercase)

        #Add lowercase letters if selected
        if lowercase_checkbox.get():
            character_groups.append(string.ascii_lowercase)

        #Add numbers if selected
        if numbers_checkbox.get():
            character_groups.append(string.digits)

        #Add special characters if selected
        if special_checkbox.get():
            character_groups.append(string.punctuation)

        #Check that at least one character type has been selected
        if not character_groups:

            message_label.configure(
                text="Please select at least one character type.",
                text_color="#E57373"
            )
            return

        #Combine all selected character groups into one pool
        character_pool = "".join(character_groups)

        #Start building the password with at least one character
        #from each selected group
        password_characters = [
            secrets.choice(group)
            for group in character_groups
        ]

        #Fill the remaining length using the character pool
        while len(password_characters) < password_length:

            password_characters.append(
                secrets.choice(character_pool)
            )

        #Securely shuffle the required characters
        secrets.SystemRandom().shuffle(password_characters)

        #Combine the characters into the final password
        generated_password = "".join(password_characters)

        #Display the generated password
        password_entry.configure(state="normal")
        password_entry.delete(0, "end")
        password_entry.insert(0, generated_password)
        password_entry.configure(state="readonly")

        #Display a success message
        message_label.configure(
            text="Password generated!",
            text_color="#86B99A"
        )

    #Function to copy the generated password to clipboard
    def copy_password():

        #Retrieve the generated password
        password = password_entry.get()

        #Check that a password has been generated
        if password == "":

            message_label.configure(
                text="Generate a password before copying.",
                text_color="#E57373"
            )
            return

        #Copy the password into the system clipboard
        app.clipboard_clear()
        app.clipboard_append(password)

        #Display a confirmation message
        message_label.configure(
            text="Password copied to clipboard.",
            text_color="#86B99A"
        )

    #Page heading
    heading = ctk.CTkLabel(
        generator_frame,
        text="Password Generator",
        font=("Segoe UI", 28, "bold"),
        text_color="#F4F4F5"
    )

    heading.pack(anchor="w", padx=35, pady=(35, 5))

    #Page subtitle
    subtitle = ctk.CTkLabel(
        generator_frame,
        text="Create a secure, Keyhaven approved password.",
        font=("Segoe UI", 13),
        text_color="#A1A1AA"
    )

    subtitle.pack(anchor="w", padx=35, pady=(0, 25))

    #Password length heading
    length_title = ctk.CTkLabel(
        generator_frame,
        text="Password Length",
        font=("Segoe UI", 17, "bold"),
        text_color="#F4F4F5"
    )

    length_title.pack(anchor="w", padx=35, pady=(5, 5))

    #Password length input field
    length_entry = ctk.CTkEntry(
        generator_frame,
        width=100,
        height=38,
        font=("Segoe UI", 13),
        fg_color="#181A1D",
        border_color="#454B52"
    )

    length_entry.insert(0, "16")
    length_entry.pack(anchor="w", padx=35, pady=5)

    #Character requirements heading
    options_title = ctk.CTkLabel(
        generator_frame,
        text="Character Requirements",
        font=("Segoe UI", 17, "bold"),
        text_color="#F4F4F5"
    )

    options_title.pack(anchor="w", padx=35, pady=(20, 10))

    #Uppercase letters checkbox
    uppercase_checkbox = ctk.CTkCheckBox(
        generator_frame,
        text="Include uppercase letters (A-Z)",
        text_color="#F4F4F5",
        fg_color="#454B52",
        hover_color="#5A626B"
    )

    uppercase_checkbox.select()
    uppercase_checkbox.pack(anchor="w", padx=35, pady=5)

    #Lowercase letters checkbox
    lowercase_checkbox = ctk.CTkCheckBox(
        generator_frame,
        text="Include lowercase letters (a-z)",
        text_color="#F4F4F5",
        fg_color="#454B52",
        hover_color="#5A626B"
    )

    lowercase_checkbox.select()
    lowercase_checkbox.pack(anchor="w", padx=35, pady=5)

    #Numbers checkbox
    numbers_checkbox = ctk.CTkCheckBox(
        generator_frame,
        text="Include numbers (0-9)",
        text_color="#F4F4F5",
        fg_color="#454B52",
        hover_color="#5A626B"
    )

    numbers_checkbox.select()
    numbers_checkbox.pack(anchor="w", padx=35, pady=5)

    #Special characters checkbox
    special_checkbox = ctk.CTkCheckBox(
        generator_frame,
        text="Include special characters (!, @, #, etc.)",
        text_color="#F4F4F5",
        fg_color="#454B52",
        hover_color="#5A626B"
    )

    special_checkbox.select()
    special_checkbox.pack(anchor="w", padx=35, pady=5)

    #Generate password button
    generate_button = ctk.CTkButton(
        generator_frame,
        text="Generate Password",
        width=220,
        height=40,
        fg_color="#454B52",
        hover_color="#5A626B",
        text_color="#FFFFFF",
        command=generate_password
    )

    generate_button.pack(anchor="w", padx=35, pady=(25, 15))

    #Generated password heading
    result_title = ctk.CTkLabel(
        generator_frame,
        text="Generated Password",
        font=("Segoe UI", 17, "bold"),
        text_color="#F4F4F5"
    )

    result_title.pack(anchor="w", padx=35, pady=(5, 5))

    #Password output field
    password_entry = ctk.CTkEntry(
        generator_frame,
        width=400,
        height=42,
        font=("Consolas", 14),
        fg_color="#181A1D",
        border_color="#454B52",
        state="readonly"
    )

    password_entry.pack(anchor="w", padx=35, pady=5)

    #Copy password button
    copy_button = ctk.CTkButton(
        generator_frame,
        text="Copy to Clipboard",
        width=180,
        height=35,
        fg_color="#383D43",
        hover_color="#555B63",
        text_color="#FFFFFF",
        command=copy_password
    )

    copy_button.pack(anchor="w", padx=35, pady=10)

    #Message label for success and error messages
    message_label = ctk.CTkLabel(
        generator_frame,
        text="",
        font=("Segoe UI", 12),
        text_color="#A1A1AA"
    )

    message_label.pack(anchor="w", padx=35, pady=5)

    #Return to dashboard button
    back_button = ctk.CTkButton(
        generator_frame,
        text="Return to dashboard",
        fg_color="#383D43",
        hover_color="#555B63",
        text_color="#FFFFFF",
        command=return_to_dashboard
    )

    back_button.pack(anchor="w", padx=35, pady=20)

    return generator_frame


            

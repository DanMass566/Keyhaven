
import customtkinter as ctk


#Login screen
def create_login_screen(app, login_callback):

    #Create the main login container
    login_frame = ctk.CTkFrame(
        app,
        width=400,
        height=420,
        corner_radius=15,
        fg_color="#24282D"
    )

    login_frame.place(relx=0.5, rely=0.5, anchor="center")


    #Function to allow user to show or hide password
    def toggle_password():

        #Check whether password is currently hidden
        if password_entry.cget("show") == "*":

            #Make password visible
            password_entry.configure(show="")
            show_button.configure(text="Hide")

        else:

            #Hide the password again
            password_entry.configure(show="*")
            show_button.configure(text="Show")


    #function to check the password entered by user
    def login():

        #Retrieve the text entered into the password field
        entered_password = password_entry.get()

        #Compare with temporary master password
        if login_callback(entered_password):

            #Open the dashboard
            pass

        else:

            #Display an error if master password is incorrect
            message_label.configure(
                text="Incorrect password, please try again.",
                text_color="#E57373"
            )


    #App title
    title_label = ctk.CTkLabel(
        login_frame,
        text="KEYHAVEN",
        font=("Segoe UI", 32, "bold"),
        text_color="#F4F4F5"
    )

    title_label.pack(pady=(45,5))


    #App subtitle
    subtitle_label = ctk.CTkLabel(
        login_frame,
        text="Password Vault",
        font=("Segoe UI", 14),
        text_color="#A1A1AA"
    )

    subtitle_label.pack(pady=(0, 30))


    #Login heading
    login_label = ctk.CTkLabel(
        login_frame,
        text="Log in to access your vault.",
        font=("Segoe UI", 20, "bold"),
        text_color="#F4F4F5"
    )

    login_label.pack(pady=(0, 15))


    #Password input field
    password_entry = ctk.CTkEntry(
        login_frame,
        width=280,
        height=40,
        placeholder_text="Enter Password",
        show="*",
        font=("Segoe UI", 13),
        fg_color="#181A1D",
        border_color="#454B52"
    )

    password_entry.pack(pady=10)


    #Show/Hide Password Button
    show_button = ctk.CTkButton(
        login_frame,
        text="Show",
        width=60,
        height=25,
        fg_color="transparent",
        hover_color="#383D43",
        text_color="#C5CBD2",
        command=toggle_password
    )

    show_button.pack(pady=2)


    #Label to display log in success/error message
    message_label = ctk.CTkLabel(
        login_frame,
        text="",
        font=("Segoe UI", 11),
        text_color="#A1A1AA"
    )

    message_label.pack(pady=5)


    #Login button
    login_button = ctk.CTkButton(
        login_frame,
        text="Log In",
        width=280,
        height=42,
        font=("Segoe UI", 14, "bold"),
        fg_color="#454B52",
        hover_color="#5A626B",
        text_color="#FFFFFF",
        command=login
    )

    login_button.pack(pady=(20, 10))

    return login_frame

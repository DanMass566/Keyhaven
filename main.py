
import customtkinter as ctk

from screens.login import create_login_screen
from screens.dashboard import create_dashboard_screen
from screens.vault import create_vault_screen
from screens.pass_generator import create_generator_screen


#Set the application appearence
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

#Main application window
app = ctk.CTk()

#Set title and dimensions
app.title("Keyhaven - Password Manager")
app.geometry("1000x650")


#TEMPORARY LOGIN - PROTOTYPE
MASTER_PASSWORD = "MPass2027!"

#SAMPLE PASSWORD DATA - PROTOTYPE
#All fictional entries, not real passwords
credentials = [
    {"website": "Google", "username": "daniel@gmail.com"},
    {"website": "Steam", "username": "gamer@gmail.com"},
    {"website": "GitHub", "username": "coder@gmail.com"}
]


#Keep track of the screen currently being displayed
current_screen = None


#Function to remove the current screen
def clear_current_screen():

    global current_screen

    #Remove the current screen if one exists
    if current_screen is not None:
        current_screen.destroy()
        current_screen = None


#Function to check the password entered by user
def login(entered_password):

    #Compare with temporary master password
    if entered_password == MASTER_PASSWORD:

        #Open the dashboard
        show_dashboard()

        return True

    #Return False when the password is incorrect
    return False


#Function to display the login screen
def show_login():

    global current_screen

    #Remove the current screen
    clear_current_screen()

    #Create and display the login screen
    current_screen = create_login_screen(
        app,
        login
    )


#Dashboard function
def show_dashboard():

    global current_screen

    #Remove the current screen
    clear_current_screen()

    #Create the dashboard and connect its navigation buttons
    dashboard_frame = create_dashboard_screen(
        app,
        credentials,
        open_vault,
        open_generator,
        logout
    )

    #Remember the dashboard as the current screen
    current_screen = dashboard_frame

    #Display the dashboard
    dashboard_frame.pack(fill="both", expand=True)


#Function to open My Vault
def open_vault():

    global current_screen

    #Remove the current screen
    clear_current_screen()

    #Create the Vault and connect its return button
    vault_frame = create_vault_screen(
        app,
        credentials,
        return_to_dashboard
    )

    #Remember the Vault as the current screen
    current_screen = vault_frame

    #Display the Vault
    vault_frame.pack(fill="both", expand=True)

#Function to open Password Generator 
def open_generator():

    global current_screen

    #Remove the current screen
    clear_current_screen()

    #Create the Password Generator screen and connect its return button
    generator_frame = create_generator_screen(
        app,
        return_to_dashboard
    )

    #Remember the Generator as the current screen
    current_screen = generator_frame

    #Display the password generator 
    generator_frame.pack(fill="both", expand=True)


#Function to return to dashboard
def return_to_dashboard():

    #Recreate the dashboard
    show_dashboard()


#Log out function
def logout():

    #Bring the login screen back
    show_login()


#Display login page when Keyhaven starts
show_login()

#Start the application event loop
app.mainloop()


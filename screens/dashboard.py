
import customtkinter as ctk


#Dashboard function
def create_dashboard_screen(app, credentials, open_vault, open_generator, logout):

    #Create the dashboards main container
    dashboard_frame = ctk.CTkFrame(
        app,
        fg_color="#111315",
        corner_radius=0
    )

    #Sidebar
    sidebar = ctk.CTkFrame(
        dashboard_frame,
        width=220,
        corner_radius=0,
        fg_color="#1B1E22"
    )

    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    #Application branding
    logo = ctk.CTkLabel(
        sidebar,
        text="KEYHAVEN",
        font=("Segoe UI", 25, "bold"),
        text_color="#F4F4F5"
    )

    logo.pack(pady=(35,40))

    #Sidebar navigation heading
    menu_label = ctk.CTkLabel(
        sidebar,
        text="NAVIGATION",
        font=("Segoe UI", 11, "bold"),
        text_color="#737980"
    )

    menu_label.pack(anchor="w", padx=25, pady=(0,15))

    #Dashboard navigation button
    dashboard_button = ctk.CTkButton(
        sidebar,
        text="Dashboard",
        anchor="w",
        fg_color="#383D43",
        hover_color="#454B52",
        text_color="#FFFFFF",
        command=lambda: None
    )

    dashboard_button.pack(fill="x", padx=15, pady=5)

    #My Vault navigation button
    vault_button = ctk.CTkButton(
        sidebar,
        text="My Vault",
        anchor="w",
        fg_color="transparent",
        hover_color="#383D43",
        text_color="#C5CBD2",
        command=open_vault
    )

    vault_button.pack(fill="x", padx=15, pady=5)

    #Password Generator navigation button
    generator_button = ctk.CTkButton(
    sidebar,
    text="Password Generator",
    anchor="w",
    fg_color="transparent",
    hover_color="#383D43",
    text_color="#C5CBD2",
    command=open_generator
)

    generator_button.pack(fill="x", padx=15, pady=5) 

    #Settings navigation button
    settings_button = ctk.CTkButton(
        sidebar,
        text="Settings",
        anchor="w",
        fg_color="transparent",
        hover_color="#383D43",
        text_color="#C5CBD2",
        command=lambda: None
    )

    settings_button.pack(fill="x", padx=15, pady=5)

    #Main dashboard content container
    content = ctk.CTkFrame(
        dashboard_frame,
        fg_color="transparent"
    )

    content.pack(side="left", fill="both", expand=True, padx=35, pady=30)

    #Dashboard heading
    heading = ctk.CTkLabel(
        content,
        text="Dashboard",
        font=("Segoe UI", 28, "bold"),
        text_color="#F4F4F5"
    )

    heading.pack(anchor="w")

    #Dashboard subtitle
    subtitle = ctk.CTkLabel(
        content,
        text="Welcome back to your password vault.",
        font=("Segoe UI", 13),
        text_color="#A1A1AA"
    )

    subtitle.pack(anchor="w", pady=(5, 25))

    #Overview Cards
    overview_frame = ctk.CTkFrame(
        content,
        fg_color="transparent"
    )

    overview_frame.pack(fill="x", pady=10)

    #Card showing the number of saved passwords
    password_card = ctk.CTkFrame(
        overview_frame,
        fg_color="#24282D",
        corner_radius=12
    )

    password_card.pack(side="left", fill="both", expand=True, padx=(0,10))

    password_title = ctk.CTkLabel(
        password_card,
        text="SAVED PASSWORDS",
        font=("Segoe UI", 12, "bold"),
        text_color="#A1A1AA"
    )

    password_title.pack(anchor="w", padx=20, pady=(20,5))

    password_count = ctk.CTkLabel(
        password_card,
        text=str(len(credentials)),
        font=("Segoe UI", 24, "bold"),
        text_color="#F4F4F5"
    )

    password_count.pack(anchor="w", padx=20, pady=(0,20))

    #Card showing the security status 
    security_card = ctk.CTkFrame(
        overview_frame,
        fg_color="#24282D",
        corner_radius=12
    )

    security_card.pack(side="left", fill="both", expand=True, padx=(10,0))

    security_title = ctk.CTkLabel(
        security_card,
        text="SECURITY STATUS",
        font=("Segoe UI", 12, "bold"),
        text_color="#A1A1AA"
    )

    security_title.pack(anchor="w", padx=20, pady=(20, 5))

    #MOCK STATUS - PROTOTYPE DEMO PURPOSES
    security_status = ctk.CTkLabel(
        security_card,
        text="Good",
        font=("Segoe UI", 24, "bold"),
        text_color="#86B99A"
    )

    security_status.pack(anchor="w", padx=20, pady=(0, 20))

    #Recent Credential Entries
    recent_title = ctk.CTkLabel(
        content,
        text="Recent Key Entries",
        font=("Segoe UI", 20, "bold"),
        text_color="#F4F4F5"
    )

    recent_title.pack(anchor="w", pady=(35, 15))

    #Container for credential entries
    credentials_frame = ctk.CTkFrame(
        content,
        fg_color="#24282D",
        corner_radius=12,
    )

    credentials_frame.pack(fill="x")

    #Display each example credential
    for credential in credentials:

        #Row for each website
        credential_row = ctk.CTkFrame(
            credentials_frame,
            fg_color="transparent"
        )

        credential_row.pack(fill="x", padx=15, pady=12)

        #Display the website title
        website_label = ctk.CTkLabel(
            credential_row,
            text=credential["website"],
            font=("Segoe UI", 14, "bold"),
            text_color="#F4F4F5"
        )

        website_label.pack(side="left")

        #Display associated username
        username_label = ctk.CTkLabel(
            credential_row,
            text=credential["username"],
            font=("Segoe UI", 12),
            text_color="#A1A1AA"
        )

        username_label.pack(side="right")

    #Log out function
    logout_button = ctk.CTkButton(
        sidebar,
        text="Log Out",
        fg_color="#383D43",
        hover_color="#555B63",
        text_color="#FFFFFF",
        command=logout
    )

    logout_button.pack(side="bottom", fill="x", padx=15, pady=25)

    return dashboard_frame

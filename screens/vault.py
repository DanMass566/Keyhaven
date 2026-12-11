
import customtkinter as ctk


#My Vault function
def create_vault_screen(app, credentials, return_to_dashboard):

    #Create the main vault container
    vault_frame = ctk.CTkFrame(
        app,
        fg_color="#111315",
        corner_radius=0
    )

    #Vault heading
    vault_title = ctk.CTkLabel(
        vault_frame,
        text="My Vault",
        font=("Segoe UI", 28, "bold"),
        text_color="#F4F4F5"
    )

    vault_title.pack(anchor="w", padx=35, pady=(35, 5))

    #Vault subtitle
    vault_subtitle = ctk.CTkLabel(
        vault_frame,
        text="Manage your saved keys.",
        font=("Segoe UI", 13),
        text_color="#A1A1AA"
    )

    vault_subtitle.pack(anchor="w", padx=35, pady=(0, 25))

    #Display saved credentials
    for credential in credentials:

        credential_label = ctk.CTkLabel(
            vault_frame,
            text=f"{credential['website']} - {credential['username']}",
            font=("Segoe UI", 14),
            text_color="#F4F4F5"
        )

        credential_label.pack(anchor="w", padx=45, pady=10)

    #Return to dashboard button
    back_button = ctk.CTkButton(
        vault_frame,
        text="Return to dashboard",
        command=return_to_dashboard
    )

    back_button.pack(anchor="w", padx=35, pady=30)

    return vault_frame

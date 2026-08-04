import customtkinter as ctk
from tkinter import messagebox
from docxtpl import DocxTemplate

ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Dealer Letter Generator")
app.geometry("500x650")


def generate_letter():

    context = {
        "date": date_entry.get(),
        "dealer_name": dealer_entry.get(),
        "dealer_address": address_entry.get("1.0", "end").strip(),
        "subject": subject_entry.get(),
        "month": month_entry.get(),
        "sales": sales_entry.get(),
        "remarks": remarks_entry.get("1.0", "end").strip()
    }

    doc = DocxTemplate("templates/Dealer_Letter_Template.docx")

    doc.render(context)

    filename = f"output/{dealer_entry.get()}.docx"

    doc.save(filename)

    messagebox.showinfo("Success", f"Letter saved as\n{filename}")


ctk.CTkLabel(app, text="Date").pack(pady=5)
date_entry = ctk.CTkEntry(app, width=400)
date_entry.pack()

ctk.CTkLabel(app, text="Dealer Name").pack(pady=5)
dealer_entry = ctk.CTkEntry(app, width=400)
dealer_entry.pack()

ctk.CTkLabel(app, text="Dealer Address").pack(pady=5)
address_entry = ctk.CTkTextbox(app, width=400, height=60)
address_entry.pack()

ctk.CTkLabel(app, text="Subject").pack(pady=5)
subject_entry = ctk.CTkEntry(app, width=400)
subject_entry.pack()

ctk.CTkLabel(app, text="Month").pack(pady=5)
month_entry = ctk.CTkEntry(app, width=400)
month_entry.pack()

ctk.CTkLabel(app, text="Sales").pack(pady=5)
sales_entry = ctk.CTkEntry(app, width=400)
sales_entry.pack()

ctk.CTkLabel(app, text="Remarks").pack(pady=5)
remarks_entry = ctk.CTkTextbox(app, width=400, height=100)
remarks_entry.pack()

ctk.CTkButton(
    app,
    text="Generate Letter",
    command=generate_letter,
    width=200
).pack(pady=20)

app.mainloop()
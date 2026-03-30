from tkinter import *
from tkinter import ttk, messagebox
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# ---------------- GOOGLE SHEETS SETUP ---------------- #
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)

sheet = client.open_by_url(
    "https://docs.google.com/spreadsheets/d/1tTG_zBJz-txYtrLEoONzgo4om-vUXKAWmDD4Wg12EuE"
).worksheet("MetaData")

# ---------------- TKINTER SETUP ---------------- #
root = Tk()
root.title("Admin Dashboard")
root.geometry("1100x650")
root.config(bg="#ecf0f1")  # Light professional background

# ---------------- VARIABLES ---------------- #
name = StringVar()
mobile = StringVar()
url = StringVar()

# ---------------- FUNCTIONS ---------------- #
def displayall():
    tv.delete(*tv.get_children())
    data = sheet.get_all_records()
    for row in data:
        tv.insert("", END, values=(row.get("Name", ""), row.get("Mobile", ""), row.get("Url", "")))

def getData(event):
    selected = tv.focus()
    if not selected:
        return
    data = tv.item(selected, "values")
    if not data or len(data) < 3:
        return
    name.set(data[0])
    mobile.set(data[1])
    url.set(data[2])

def clearall():
    name.set("")
    mobile.set("")
    url.set("")

def add_user():
    if name.get() == "" or mobile.get() == "":
        messagebox.showerror("Error", "Name & Mobile required")
        return
    sheet.append_row([mobile.get(), url.get(), name.get()])
    messagebox.showinfo("Success", "User Added")
    clearall()
    displayall()

def update_user():
    mob = mobile.get()
    data = sheet.get_all_records()
    for i, row in enumerate(data, start=2):
        if str(row["Mobile"]) == mob:
            sheet.update(f"B{i}:C{i}", [[url.get(), name.get()]])
            messagebox.showinfo("Success", "User Updated")
            clearall()
            displayall()
            return
    messagebox.showerror("Error", "User not found")

def delete_user():
    mob = mobile.get()
    data = sheet.get_all_records()
    for i, row in enumerate(data, start=2):
        if str(row["Mobile"]) == mob:
            sheet.delete_rows(i)
            messagebox.showinfo("Success", "User Deleted")
            clearall()
            displayall()
            return
    messagebox.showerror("Error", "User not found")

# ---------------- UI ---------------- #
# -------- Input Card Frame -------- #
input_frame = Frame(root, bg="white", bd=2, relief=RIDGE, padx=20, pady=20)
input_frame.pack(fill=X, padx=30, pady=20)

# Labels & Entries
Label(input_frame, text="Name", bg="white", fg="#2c3e50", font=("Helvetica", 11, "bold")).grid(row=0, column=0, padx=5, pady=5, sticky=W)
Entry(input_frame, textvariable=name, width=25, bd=2, relief=GROOVE).grid(row=0, column=1, padx=10, pady=5)

Label(input_frame, text="Mobile", bg="white", fg="#2c3e50", font=("Helvetica", 11, "bold")).grid(row=0, column=2, padx=5, pady=5, sticky=W)
Entry(input_frame, textvariable=mobile, width=25, bd=2, relief=GROOVE).grid(row=0, column=3, padx=10, pady=5)

Label(input_frame, text="URL", bg="white", fg="#2c3e50", font=("Helvetica", 11, "bold")).grid(row=0, column=4, padx=5, pady=5, sticky=W)
Entry(input_frame, textvariable=url, width=35, bd=2, relief=GROOVE).grid(row=0, column=5, padx=10, pady=5)

# -------- Button Frame -------- #
button_frame = Frame(root, bg="#ecf0f1")
button_frame.pack(fill=X, padx=30, pady=10)

# Helper to create modern buttons
def create_button(parent, text, command, bg_color):
    btn = Button(parent, text=text, command=command, bg=bg_color, fg="white",
                 font=("Helvetica", 10, "bold"), bd=0, activebackground="#34495e",
                 cursor="hand2", width=15, pady=5)
    btn.pack(side=LEFT, padx=10)
    return btn

create_button(button_frame, "Add", add_user, "#27ae60")
create_button(button_frame, "Update", update_user, "#2980b9")
create_button(button_frame, "Delete", delete_user, "#c0392b")
create_button(button_frame, "Clear", clearall, "#f39c12")

# -------- Table Frame -------- #
table_frame = Frame(root, bg="#ecf0f1")
table_frame.pack(fill=BOTH, expand=True, padx=30, pady=20)

# Scrollbars
scroll_y = Scrollbar(table_frame, orient=VERTICAL)
scroll_y.pack(side=RIGHT, fill=Y)

scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
scroll_x.pack(side=BOTTOM, fill=X)

# Treeview Style
style = ttk.Style()
style.theme_use("clam")  # Modern theme
style.configure("Treeview",
                background="white",
                foreground="black",
                rowheight=30,
                fieldbackground="white",
                font=("Helvetica", 10))
style.map("Treeview",
          background=[('selected', '#2980b9')],
          foreground=[('selected', 'white')])

style.configure("Treeview.Heading",
                background="#34495e",
                foreground="white",
                font=("Helvetica", 11, "bold"))

# Treeview
tv = ttk.Treeview(
    table_frame,
    columns=("Name", "Mobile", "URL"),
    show="headings",
    yscrollcommand=scroll_y.set,
    xscrollcommand=scroll_x.set
)

scroll_y.config(command=tv.yview)
scroll_x.config(command=tv.xview)

# Columns
tv.heading("Name", text="Name")
tv.heading("Mobile", text="Mobile")
tv.heading("URL", text="URL")

tv.column("Name", width=200)
tv.column("Mobile", width=150)
tv.column("URL", width=400)

# Striped rows
tv.tag_configure('oddrow', background="#f2f2f2")
tv.tag_configure('evenrow', background="white")

tv.pack(fill=BOTH, expand=True)
tv.bind("<ButtonRelease-1>", getData)

# Load initial data
def load_data_with_stripes():
    tv.delete(*tv.get_children())
    data = sheet.get_all_records()
    for i, row in enumerate(data):
        tag = 'evenrow' if i % 2 == 0 else 'oddrow'
        tv.insert("", END, values=(row.get("Name", ""), row.get("Mobile", ""), row.get("Url", "")), tags=(tag,))

load_data_with_stripes()

# Override displayall to keep stripes
displayall = load_data_with_stripes

# Run the app
root.mainloop()
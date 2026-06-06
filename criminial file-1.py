from tkinter import *
from tkinter import ttk, messagebox
import pymysql

# ---------------------------- MAIN WINDOW ----------------------------
app = Tk()
app.title("Criminal Management Software")
app.state("zoomed")  # Maximized window
app['bg'] = "white"

# ---------------------------- VARIABLES ----------------------------
case_id = StringVar()
criminal_name = StringVar()
arrest_date = StringVar()
address = StringVar()
occupation = StringVar()
criminal_no = StringVar()
nick_name = StringVar()
date_of_crime = StringVar()
age = StringVar()
birth_mark = StringVar()
crime_type = StringVar()
father_name = StringVar()
gender = StringVar()
most_wanted = StringVar()

search_by = StringVar()
search_text = StringVar()

# ---------------------------- DATABASE SETUP ----------------------------
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "sultana",
    "database": "phoenix"
}

def get_db_connection():
    return pymysql.connect(**DB_CONFIG)

def create_table_if_not_exists():
    """Create criminal table if it doesn't exist"""
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS criminal (
                case_id VARCHAR(50) PRIMARY KEY,
                criminal_name VARCHAR(100),
                arrest_date VARCHAR(20),
                address TEXT,
                occupation VARCHAR(100),
                criminal_no VARCHAR(50),
                nick_name VARCHAR(100),
                date_of_crime VARCHAR(20),
                age VARCHAR(10),
                birth_mark VARCHAR(100),
                crime_type VARCHAR(100),
                father_name VARCHAR(100),
                gender VARCHAR(10),
                most_wanted VARCHAR(5)
            )
        """)
        conn.commit()
        conn.close()
    except Exception as e:
        messagebox.showerror("Database Error", f"Failed to create table:\n{e}")
        app.destroy()

# ---------------------------- FUNCTIONS ----------------------------
def fetch_criminal():
    """Fetch all records and display in treeview"""
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM criminal")
        rows = cur.fetchall()
        conn.close()

        criminal_table.delete(*criminal_table.get_children())
        for row in rows:
            criminal_table.insert('', END, values=row)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to fetch data:\n{e}")

def add_func():
    """Add new criminal record"""
    # Validation
    if (case_id.get().strip() == "" or criminal_name.get().strip() == "" or
        arrest_date.get().strip() == "" or address.get().strip() == "" or
        occupation.get().strip() == "" or criminal_no.get().strip() == "" or
        nick_name.get().strip() == "" or date_of_crime.get().strip() == "" or
        age.get().strip() == "" or birth_mark.get().strip() == "" or
        crime_type.get().strip() == "" or father_name.get().strip() == "" or
        gender.get() == "" or most_wanted.get() == ""):
        messagebox.showerror("Error", "Please fill all the fields")
        return

    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO criminal VALUES
            (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, (case_id.get().strip(), criminal_name.get().strip(),
              arrest_date.get().strip(), address.get().strip(),
              occupation.get().strip(), criminal_no.get().strip(),
              nick_name.get().strip(), date_of_crime.get().strip(),
              age.get().strip(), birth_mark.get().strip(),
              crime_type.get().strip(), father_name.get().strip(),
              gender.get(), most_wanted.get()))
        conn.commit()
        conn.close()
        fetch_criminal()
        clear()
        messagebox.showinfo("Success", "Record added successfully!")
    except pymysql.IntegrityError:
        messagebox.showerror("Error", "Case ID already exists!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to add record:\n{e}")

def clear():
    """Clear all input fields"""
    case_id.set("")
    criminal_name.set("")
    arrest_date.set("")
    address.set("")
    occupation.set("")
    criminal_no.set("")
    nick_name.set("")
    date_of_crime.set("")
    age.set("")
    birth_mark.set("")
    crime_type.set("")
    father_name.set("")
    gender.set("")
    most_wanted.set("")

def update():
    """Update selected criminal record"""
    if case_id.get().strip() == "":
        messagebox.showwarning("Warning", "Please select a record to update!")
        return

    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""
            UPDATE criminal SET
                criminal_name=%s, arrest_date=%s, address=%s,
                occupation=%s, criminal_no=%s, nick_name=%s,
                date_of_crime=%s, age=%s, birth_mark=%s,
                crime_type=%s, father_name=%s, gender=%s, most_wanted=%s
            WHERE case_id=%s
        """, (criminal_name.get().strip(), arrest_date.get().strip(),
              address.get().strip(), occupation.get().strip(),
              criminal_no.get().strip(), nick_name.get().strip(),
              date_of_crime.get().strip(), age.get().strip(),
              birth_mark.get().strip(), crime_type.get().strip(),
              father_name.get().strip(), gender.get(), most_wanted.get(),
              case_id.get().strip()))
        conn.commit()
        conn.close()
        fetch_criminal()
        clear()
        messagebox.showinfo("Success", "Record updated successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to update record:\n{e}")

def delete():
    """Delete selected criminal record"""
    if case_id.get().strip() == "":
        messagebox.showwarning("Warning", "Please select a record to delete!")
        return

    if messagebox.askyesno("Confirm", "Are you sure you want to delete this record?"):
        try:
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute("DELETE FROM criminal WHERE case_id=%s", (case_id.get().strip(),))
            conn.commit()
            conn.close()
            fetch_criminal()
            clear()
            messagebox.showinfo("Success", "Record deleted successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to delete record:\n{e}")

def get_cursor(event):
    """Populate entry fields when treeview row is selected"""
    selected = criminal_table.selection()
    if not selected:
        return
    item = criminal_table.item(selected[0])
    row = item["values"]
    if row:
        case_id.set(row[0])
        criminal_name.set(row[1])
        arrest_date.set(row[2])
        address.set(row[3])
        occupation.set(row[4])
        criminal_no.set(row[5])
        nick_name.set(row[6])
        date_of_crime.set(row[7])
        age.set(row[8])
        birth_mark.set(row[9])
        crime_type.set(row[10])
        father_name.set(row[11])
        gender.set(row[12])
        most_wanted.set(row[13])

def search_data():
    """Search records based on selected column and keyword"""
    search_column = search_by.get()
    keyword = search_text.get().strip()

    if not search_column or not keyword:
        messagebox.showwarning("Warning", "Please select a search field and enter a keyword!")
        return

    try:
        conn = get_db_connection()
        cur = conn.cursor()
        query = f"SELECT * FROM criminal WHERE {search_column} LIKE %s"
        cur.execute(query, (f"%{keyword}%",))
        rows = cur.fetchall()
        conn.close()

        criminal_table.delete(*criminal_table.get_children())
        for row in rows:
            criminal_table.insert('', END, values=row)

        if not rows:
            messagebox.showinfo("No Results", "No matching records found.")
    except Exception as e:
        messagebox.showerror("Error", f"Search failed:\n{e}")

# ---------------------------- UI BUILDING ----------------------------
# Title Bar
title_frame = Frame(app, bg="#B9D9EB", height=60)
title_frame.pack(fill=X, side=TOP)
Label(title_frame, text="CRIMINAL MANAGEMENT SOFTWARE", bg="#B9D9EB",
      fg="black", font=("Arial", 25, "bold")).pack(expand=True)

# Main container frame
main_frame = Frame(app, bg="white")
main_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)

# Frame for Criminal Information (Input Form)
info_frame = LabelFrame(main_frame, text="Criminal Information", bg="white",
                        fg="red", font=("Arial", 12, "bold"))
info_frame.pack(fill=X, pady=5)

# Row 0
Label(info_frame, text="Case ID:", fg="black", bg="white", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=10, pady=5, sticky="e")
Entry(info_frame, textvariable=case_id, bg="white", fg="black", bd=2, font=("Arial", 10, "bold"), width=20).grid(row=0, column=1, padx=5, pady=5)

Label(info_frame, text="Criminal Name:", fg="black", bg="white", font=("Arial", 10, "bold")).grid(row=0, column=2, padx=10, pady=5, sticky="e")
Entry(info_frame, textvariable=criminal_name, bg="white", fg="black", bd=2, font=("Arial", 10, "bold"), width=20).grid(row=0, column=3, padx=5, pady=5)

Label(info_frame, text="Arrest Date:", fg="black", bg="white", font=("Arial", 10, "bold")).grid(row=0, column=4, padx=10, pady=5, sticky="e")
Entry(info_frame, textvariable=arrest_date, bg="white", fg="black", bd=2, font=("Arial", 10, "bold"), width=20).grid(row=0, column=5, padx=5, pady=5)

# Row 1
Label(info_frame, text="Address:", fg="black", bg="white", font=("Arial", 10, "bold")).grid(row=1, column=0, padx=10, pady=5, sticky="e")
Entry(info_frame, textvariable=address, bg="white", fg="black", bd=2, font=("Arial", 10, "bold"), width=20).grid(row=1, column=1, padx=5, pady=5)

Label(info_frame, text="Occupation:", fg="black", bg="white", font=("Arial", 10, "bold")).grid(row=1, column=2, padx=10, pady=5, sticky="e")
Entry(info_frame, textvariable=occupation, bg="white", fg="black", bd=2, font=("Arial", 10, "bold"), width=20).grid(row=1, column=3, padx=5, pady=5)

Label(info_frame, text="Criminal No:", fg="black", bg="white", font=("Arial", 10, "bold")).grid(row=1, column=4, padx=10, pady=5, sticky="e")
Entry(info_frame, textvariable=criminal_no, bg="white", fg="black", bd=2, font=("Arial", 10, "bold"), width=20).grid(row=1, column=5, padx=5, pady=5)

# Row 2
Label(info_frame, text="Nick Name:", fg="black", bg="white", font=("Arial", 10, "bold")).grid(row=2, column=0, padx=10, pady=5, sticky="e")
Entry(info_frame, textvariable=nick_name, bg="white", fg="black", bd=2, font=("Arial", 10, "bold"), width=20).grid(row=2, column=1, padx=5, pady=5)

Label(info_frame, text="Date of Crime:", fg="black", bg="white", font=("Arial", 10, "bold")).grid(row=2, column=2, padx=10, pady=5, sticky="e")
Entry(info_frame, textvariable=date_of_crime, bg="white", fg="black", bd=2, font=("Arial", 10, "bold"), width=20).grid(row=2, column=3, padx=5, pady=5)

Label(info_frame, text="Age:", fg="black", bg="white", font=("Arial", 10, "bold")).grid(row=2, column=4, padx=10, pady=5, sticky="e")
Entry(info_frame, textvariable=age, bg="white", fg="black", bd=2, font=("Arial", 10, "bold"), width=20).grid(row=2, column=5, padx=5, pady=5)

# Row 3
Label(info_frame, text="Birth Mark:", fg="black", bg="white", font=("Arial", 10, "bold")).grid(row=3, column=0, padx=10, pady=5, sticky="e")
Entry(info_frame, textvariable=birth_mark, bg="white", fg="black", bd=2, font=("Arial", 10, "bold"), width=20).grid(row=3, column=1, padx=5, pady=5)

Label(info_frame, text="Crime Type:", fg="black", bg="white", font=("Arial", 10, "bold")).grid(row=3, column=2, padx=10, pady=5, sticky="e")
Entry(info_frame, textvariable=crime_type, bg="white", fg="black", bd=2, font=("Arial", 10, "bold"), width=20).grid(row=3, column=3, padx=5, pady=5)

Label(info_frame, text="Father Name:", fg="black", bg="white", font=("Arial", 10, "bold")).grid(row=3, column=4, padx=10, pady=5, sticky="e")
Entry(info_frame, textvariable=father_name, bg="white", fg="black", bd=2, font=("Arial", 10, "bold"), width=20).grid(row=3, column=5, padx=5, pady=5)

# Row 4
Label(info_frame, text="Gender:", fg="black", bg="white", font=("Arial", 10, "bold")).grid(row=4, column=0, padx=10, pady=5, sticky="e")
gender_combo = ttk.Combobox(info_frame, textvariable=gender, values=("Male", "Female"), font=("Arial", 10, "bold"), width=18)
gender_combo.grid(row=4, column=1, padx=5, pady=5)

Label(info_frame, text="Most Wanted:", fg="black", bg="white", font=("Arial", 10, "bold")).grid(row=4, column=2, padx=10, pady=5, sticky="e")
wanted_combo = ttk.Combobox(info_frame, textvariable=most_wanted, values=("Yes", "No"), font=("Arial", 10, "bold"), width=18)
wanted_combo.grid(row=4, column=3, padx=5, pady=5)

# Row 5: Buttons
button_frame = Frame(info_frame, bg="white")
button_frame.grid(row=5, column=0, columnspan=6, pady=15)

Button(button_frame, text="Record Save", command=add_func, bg="#B9D9EB", fg="black", width=12, font=("Arial", 10, "bold")).pack(side=LEFT, padx=5)
Button(button_frame, text="Update", command=update, bg="#B9D9EB", fg="black", width=12, font=("Arial", 10, "bold")).pack(side=LEFT, padx=5)
Button(button_frame, text="Delete", command=delete, bg="#B9D9EB", fg="black", width=12, font=("Arial", 10, "bold")).pack(side=LEFT, padx=5)
Button(button_frame, text="Clear", command=clear, bg="#B9D9EB", fg="black", width=12, font=("Arial", 10, "bold")).pack(side=LEFT, padx=5)

# Frame for Search
search_frame = LabelFrame(main_frame, text="Search Criminal Record", bg="white",
                          fg="red", font=("Arial", 12, "bold"))
search_frame.pack(fill=X, pady=5)

Label(search_frame, text="Search By:", bg="white", fg="black", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=10, pady=8, sticky="e")
search_combo = ttk.Combobox(search_frame, textvariable=search_by, font=("Arial", 10, "bold"), width=20)
search_combo['values'] = ("case_id", "criminal_name", "arrest_date", "address",
                          "occupation", "criminal_no", "nick_name", "date_of_crime",
                          "age", "birth_mark", "crime_type", "father_name", "gender", "most_wanted")
search_combo.grid(row=0, column=1, padx=5, pady=8)

Label(search_frame, text="Keyword:", bg="white", fg="black", font=("Arial", 10, "bold")).grid(row=0, column=2, padx=10, pady=8, sticky="e")
Entry(search_frame, textvariable=search_text, bg="white", fg="black", bd=2, font=("Arial", 10, "bold"), width=20).grid(row=0, column=3, padx=5, pady=8)

Button(search_frame, text="Search", command=search_data, bg="#B9D9EB", fg="black", width=10, font=("Arial", 10, "bold")).grid(row=0, column=4, padx=10, pady=8)
Button(search_frame, text="Show All", command=fetch_criminal, bg="#B9D9EB", fg="black", width=10, font=("Arial", 10, "bold")).grid(row=0, column=5, padx=10, pady=8)

# Frame for Treeview Table
table_frame = LabelFrame(main_frame, text="Criminal Information Table", bg="white",
                         fg="red", font=("Arial", 12, "bold"))
table_frame.pack(fill=BOTH, expand=True, pady=5)

# Scrollbars and Treeview
tree_container = Frame(table_frame, bg="white")
tree_container.pack(fill=BOTH, expand=True, padx=5, pady=5)

y_scroll = Scrollbar(tree_container, orient=VERTICAL)
x_scroll = Scrollbar(tree_container, orient=HORIZONTAL)

columns = ("case_id", "criminal_name", "arrest_date", "address", "occupation",
           "criminal_no", "nick_name", "date_of_crime", "age", "birth_mark",
           "crime_type", "father_name", "gender", "most_wanted")

criminal_table = ttk.Treeview(tree_container, columns=columns,
                              yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)
y_scroll.config(command=criminal_table.yview)
x_scroll.config(command=criminal_table.xview)
y_scroll.pack(side=RIGHT, fill=Y)
x_scroll.pack(side=BOTTOM, fill=X)
criminal_table.pack(fill=BOTH, expand=True)

# Configure column headings
for col in columns:
    criminal_table.heading(col, text=col.upper())
    criminal_table.column(col, width=100, minwidth=80)

criminal_table['show'] = "headings"

# Bind selection event
criminal_table.bind("<ButtonRelease-1>", get_cursor)

# ---------------------------- INITIAL LOAD ----------------------------
create_table_if_not_exists()
fetch_criminal()

# ---------------------------- MAIN LOOP ----------------------------
app.mainloop()
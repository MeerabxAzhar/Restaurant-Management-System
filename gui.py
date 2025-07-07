import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk #Python Imaging Library
import mysql.connector
from datetime import datetime 
database_info = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'rrs'
}
# Establish a connection
connection = mysql.connector.connect(**database_info)
cursor = connection.cursor()
class Table:
    def __init__(self, table_id):
        self.table_id = table_id
class User:
    def __init__(self, user_name, _):
        self.user_name = user_name
class Restaurant:
    def __init__(self):
        self.tables = []
class RestaurantReservationGUI:
    def __init__(self, restaurant):
        self.restaurant = restaurant
        self.window = tk.Tk()
        self.window.title("Restaurant Reservation System || Developed by Group 2")
        self.window.geometry("1350x900")

        # Load background image
        background_image = Image.open("background_image.png")  # Replace "background_image.jpg" with your image file
        background_image = ImageTk.PhotoImage(background_image)

        # Create a Canvas to display the background image
        canvas = tk.Canvas(self.window, width=1350, height=900)
        canvas.pack()
        canvas.create_image(0, 0, anchor=tk.NW, image=background_image)
     
        # Create a restaurant dropdown menu
        restaurant_var = tk.StringVar(self.window)
        restaurant_var.set("Select Restaurant")

        # Increase the size and font size of the dropdown menu and options
        restaurant_dropdown = ttk.Combobox(self.window, textvariable=restaurant_var, values=["Pakistani Cuisine", "Italian Cuisine", "Chinese Cuisine"], width=20, font=("Helvetica", 12))
        restaurant_dropdown.place(relx=0.1, rely=0.29, anchor=tk.W)

        # Increase the font size of the menu options
        restaurant_dropdown.option_add('*TCombobox*Listbox*Font', ("Helvetica", 12))
        
        available_table_btn = tk.Button(self.window, text="Available Tables", command=self.show_available_tables,
                                width=20, height=3, font=("Helvetica", 12), bg='#2D5653', fg='#FFF5E3')
        available_table_btn.place(relx=0.1, rely=0.4, anchor=tk.W, y=30)

        reserve_table_btn = tk.Button(self.window, text="Reserve Table", command=self.show_reserve_table_window,
                                    width=20, height=3, font=("Helvetica", 12), bg='#2D5653', fg='#FFF5E3')
        reserve_table_btn.place(relx=0.1, rely=0.6, anchor=tk.W, y=10)

        release_table_btn = tk.Button(self.window, text="Release Table", command=self.update_table_status, width=20,
                                    height=3, font=("Helvetica", 12), bg='#2D5653', fg='#FFF5E3')
        release_table_btn.place(relx=0.3, rely=0.4, anchor=tk.W, y=30)

        show_reservation_btn = tk.Button(self.window, text="Show Reservation List",
                                        command=self.show_reservation_list, width=20, height=3,
                                        font=("Helvetica", 12), bg='#2D5653', fg='#FFF5E3')
        show_reservation_btn.place(relx=0.3, rely=0.6, anchor=tk.W, y=10)

        release_table_btn = tk.Button(self.window, text="Release Table", command=self.show_release_table_window, width=20,
                                    height=3, font=("Helvetica", 12), bg='#2D5653', fg='#FFF5E3')
        release_table_btn.place(relx=0.3, rely=0.4, anchor=tk.W, y=30)

        show_reservation_btn = tk.Button(self.window, text="Show Reservation List",
                                        command=self.show_reservation_list_window, width=20, height=3,
                                        font=("Helvetica", 12), bg='#2D5653', fg='#FFF5E3')
        show_reservation_btn.place(relx=0.3, rely=0.6, anchor=tk.W, y=10)


        self.window.mainloop()

    def make_reservation(self):
        # Implement the make_reservation functionality here
        pass

    def update_table_status(self):
        # Implement the update_table_status functionality here
        pass

    def show_available_tables(self):
        # Create a new window for displaying available tables
        available_tables_window = tk.Toplevel(self.window)
        available_tables_window.title("Available Tables")
        available_tables_window.geometry("1350x900")
        # Load background image for the new window
        background_image = Image.open("Available_Tables.png")  # Replace "background_image.jpg" with your image file
        background_image = ImageTk.PhotoImage(background_image)

        # Create a Canvas to display the background image
        canvas = tk.Canvas(available_tables_window, width=1350, height=900)
        canvas.pack()
        canvas.create_image(0, 0, anchor=tk.NW, image=background_image)

       
        # Create a treeview to display the table information
        table_tree = ttk.Treeview(available_tables_window, columns=("Tables", "Available Seats"), show="headings", style="Custom.Treeview")

    # Create a treeview to display the table information
        table_tree = ttk.Treeview(available_tables_window, columns=("Tables", "Available Seats"),
                                show="headings", style="Custom.Treeview")

        # Define column headings
        table_tree.heading("Tables", text="Tables", anchor=tk.CENTER)
        table_tree.heading("Available Seats", text="Available Seats", anchor=tk.CENTER)

        # Set the background color for the entire table
        table_tree.tag_configure("Custom.Treeview", background='#FFF5E3')

        # Configure style to increase the font size
        style = ttk.Style()
        style.configure("Custom.Treeview.Heading", font=("Helvetica", 14))  # Change 14 to your desired font size

        # Retrieve data from the database and populate the treeview
        cursor.execute("SELECT `table_id`, `capacity` FROM `table`")
        result = cursor.fetchall()

        for row in result:
            # Center align the values
            table_tree.insert("", "end", values=row, tags="Custom.Treeview")
        # Center the Treeview on the screen
        table_tree.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Add a back button
        back_button = tk.Button(available_tables_window, text="Back", command=available_tables_window.destroy,
                        width=10, height=2, font=("Helvetica", 12), bg='#FFF5E3')
        back_button.place(relx=0.03, rely=0.08, anchor=tk.W)

        available_tables_window.mainloop()

    def show_reserve_table_window(self):
        # Create a new window for reserving a table
        reserve_table_window = tk.Toplevel(self.window)
        reserve_table_window.title("Reserve Table")
        reserve_table_window.geometry("1350x900")

        # Load background image for the new window
        background_image = Image.open("Reserve_Table.png")  # Replace "background_image.jpg" with your image file
        background_image = ImageTk.PhotoImage(background_image)

        # Create a Canvas to display the background image
        canvas = tk.Canvas(reserve_table_window, width=1350, height=900)
        canvas.pack()
        canvas.create_image(0, 0, anchor=tk.NW, image=background_image)

        # Label and Entry for user name
        name_label = tk.Label(reserve_table_window, text="Name:", font=("Helvetica", 11))
        name_label.place(relx=0.1, rely=0.3, anchor=tk.W)

        name_entry = tk.Entry(reserve_table_window, font=("Helvetica", 11))
        name_entry.place(relx=0.3, rely=0.3, anchor=tk.W)

        # Label and Entry for phone
        phone_label = tk.Label(reserve_table_window, text="Phone:", font=("Helvetica", 11))
        phone_label.place(relx=0.1, rely=0.4, anchor=tk.W)

        phone_entry = tk.Entry(reserve_table_window, font=("Helvetica", 11))
        phone_entry.place(relx=0.3, rely=0.4, anchor=tk.W)

        # Label and Dropdown for tables
        table_label = tk.Label(reserve_table_window, text="Tables:", font=("Helvetica", 11))
        table_label.place(relx=0.1, rely=0.5, anchor=tk.W)

        # Retrieve table IDs from the database
        cursor.execute("SELECT `table_id` FROM `table`")
        table_ids = [row[0] for row in cursor.fetchall()]

        table_var = tk.StringVar(reserve_table_window)
        table_var.set(table_ids[0])  # Default value

        table_dropdown = ttk.Combobox(reserve_table_window, textvariable=table_var, values=table_ids)
        table_dropdown.place(relx=0.3, rely=0.5, anchor=tk.W)

        # Label and Entry for reservation date
        date_label = tk.Label(reserve_table_window, text="Reservation Date (YYYY-MM-DD):", font=("Helvetica", 11))
        date_label.place(relx=0.1, rely=0.6, anchor=tk.W)

        date_entry = tk.Entry(reserve_table_window, font=("Helvetica", 11))
        date_entry.place(relx=0.3, rely=0.6, anchor=tk.W)

        # Label and Entry for reservation time
        time_label = tk.Label(reserve_table_window, text="Reservation Time (HH:MM AM/PM):", font=("Helvetica", 11))
        time_label.place(relx=0.1, rely=0.7, anchor=tk.W)

        time_entry = tk.Entry(reserve_table_window, font=("Helvetica", 11))
        time_entry.place(relx=0.3, rely=0.7, anchor=tk.W)

        # Add a back button
        back_button = tk.Button(reserve_table_window, text="Back", command=reserve_table_window.destroy,
                        width=10, height=2, font=("Helvetica", 12), bg='#FFF5E3')
        back_button.place(relx=0.03, rely=0.08, anchor=tk.W)


        # Add a Reserve Table button
        reserve_button = tk.Button(reserve_table_window, text="Reserve Table",
                           command=lambda: self.reserve_table(
                               name_entry.get(),
                               phone_entry.get(),
                               table_var.get(),
                               date_entry.get(),
                               time_entry.get(),
                               reserve_table_window
                           ), width=15, height=2, font=("Helvetica", 12), bg='#2D5653', fg='#FFF5E3')
        reserve_button.place(relx=0.34, rely=0.85, anchor=tk.W)

        reserve_table_window.mainloop()

    def reserve_table(self, name, phone, table_id, reservation_date, reservation_time, window):
        try:
            # Check if the table is available at the specified date and time
            availability_query = "SELECT * FROM `reservation` WHERE `table_id` = %s AND `date` = %s AND `time` = %s"
            cursor.execute(availability_query, (table_id, reservation_date, reservation_time))
            existing_reservation = cursor.fetchone()

            # Check if the reservation date and time are in the future
            current_datetime = datetime.now()
            reservation_datetime = datetime.strptime(f"{reservation_date} {reservation_time}", "%Y-%m-%d %I:%M %p")

            if reservation_datetime <= current_datetime:
                messagebox.showerror("Invalid Date/Time", "Reservation must be made for a future date and time.")
            elif existing_reservation:
                # Show error message if the table is not available
                messagebox.showerror("Table Not Available",
                                     f"The table {table_id} isn't available for {reservation_date} and {reservation_time}")
            else:
                # Insert reservation data into the database with an auto-increment primary key
                insert_query = "INSERT INTO `reservation` (`table_id`, `username`, `phone`, `time`, `date`) VALUES (%s, %s, %s, %s, %s)"

                cursor.execute(insert_query, (table_id, name, phone, reservation_time, reservation_date))

                connection.commit()

                # Show success message
                messagebox.showinfo("Reservation Successful", "Table reserved successfully!")

                # Close the reservation window
                window.destroy()
        except Exception as e:
            # Show error message if reservation fails
            messagebox.showerror("Reservation Error", f"Error: {str(e)}")
    def show_reservation_list(self):
        # Implement the functionality to show reservation list here
        pass
    def show_release_table_window(self):
    # Create a new window for releasing a table
       release_table_window = tk.Toplevel(self.window)
       release_table_window.title("Release Table")
       release_table_window.geometry("1350x900")

    # Load background image for the new window
       background_image = Image.open("Release_Table.png")  # Replace "background_image.jpg" with your image file
       background_image = ImageTk.PhotoImage(background_image)

    # Create a Canvas to display the background image
       canvas = tk.Canvas(release_table_window, width=1350, height=900)
       canvas.pack()
       canvas.create_image(0, 0, anchor=tk.NW, image=background_image)


    # Label and Entry for user name (similar to the Reserve Table window)
       name_label = tk.Label(release_table_window, text="Name:", font=("Helvetica", 11))
       name_label.place(relx=0.1, rely=0.3, anchor=tk.W)

       name_entry = tk.Entry(release_table_window, font=("Helvetica", 11))
       name_entry.place(relx=0.3, rely=0.3, anchor=tk.W)

    # Label and Entry for phone (similar to the Reserve Table window)
       phone_label = tk.Label(release_table_window, text="Phone:", font=("Helvetica", 11))
       phone_label.place(relx=0.1, rely=0.4, anchor=tk.W)

       phone_entry = tk.Entry(release_table_window, font=("Helvetica", 11))
       phone_entry.place(relx=0.3, rely=0.4, anchor=tk.W)

    # Label and Dropdown for tables (similar to the Reserve Table window)
       table_label = tk.Label(release_table_window, text="Tables:", font=("Helvetica", 11))
       table_label.place(relx=0.1, rely=0.5, anchor=tk.W)

       cursor.execute("SELECT `table_id` FROM `table`")
       table_ids = [row[0] for row in cursor.fetchall()]

       table_var = tk.StringVar(release_table_window)
       table_var.set(table_ids[0])  # Default value

       table_dropdown = ttk.Combobox(release_table_window, textvariable=table_var, values=table_ids)
       table_dropdown.place(relx=0.3, rely=0.5, anchor=tk.W)

    # Label and Entry for reservation date (similar to the Reserve Table window)
       date_label = tk.Label(release_table_window, text="Reservation Date (YYYY-MM-DD):", font=("Helvetica", 11))
       date_label.place(relx=0.1, rely=0.6, anchor=tk.W)

       date_entry = tk.Entry(release_table_window, font=("Helvetica", 11))
       date_entry.place(relx=0.3, rely=0.6, anchor=tk.W)

    # Label and Entry for reservation time (similar to the Reserve Table window)
       time_label = tk.Label(release_table_window, text="Reservation Time (HH:MM AM/PM):", font=("Helvetica", 11))
       time_label.place(relx=0.1, rely=0.7, anchor=tk.W)

       time_entry = tk.Entry(release_table_window, font=("Helvetica", 11))
       time_entry.place(relx=0.3, rely=0.7, anchor=tk.W)

    # Add a back button (similar to the Reserve Table window)
       back_button = tk.Button(release_table_window, text="Back", command=release_table_window.destroy,
                        width=10, height=2, font=("Helvetica", 12), bg='#FFF5E3')
       back_button.place(relx=0.03, rely=0.08, anchor=tk.W)


    # Add a Release Table button
       release_button = tk.Button(release_table_window, text="Release Table",
                               command=lambda: self.release_table(
                                   name_entry.get(),
                                   phone_entry.get(),
                                   table_var.get(),
                                   date_entry.get(),
                                   time_entry.get(),
                                   release_table_window
                               ), width=15, height=2, font=("Helvetica", 12), bg='#161510', fg='#FFF5E3')
       release_button.place(relx=0.34, rely=0.85, anchor=tk.W)

       release_table_window.mainloop()
    def release_table(self, name, phone, table_id, reservation_date, reservation_time, window):
        try:
        # Check if the reservation details match the entry in the database
           match_query = "SELECT * FROM `reservation` WHERE `table_id` = %s AND `username` = %s AND `phone` = %s AND `date` = %s AND `time` = %s"
           cursor.execute(match_query, (table_id, name, phone, reservation_date, reservation_time))
           matched_reservation = cursor.fetchone()

           if matched_reservation:
            # If the details match, delete the reservation from the database
               delete_query = "DELETE FROM `reservation` WHERE `reservation_id` = %s"
               cursor.execute(delete_query, (matched_reservation[0],))  # Using reservation_id to uniquely identify the reservation

               connection.commit()

            # Show success message
               messagebox.showinfo("Release Successful", "Table released successfully!")

            # Close the release table window
               window.destroy()
           else:
            # Show error message if the details don't match
               messagebox.showerror("Invalid Details", "No matching reservation found with the provided details.")
        except Exception as e:
        # Show error message if releasing the table fails
            messagebox.showerror("Release Error", f"Error: {str(e)}")
    def show_reservation_list_window(self):
    # Create a new window for displaying the reservation list
        reservation_list_window = tk.Toplevel(self.window)
        reservation_list_window.title("Reservation List")
        reservation_list_window.geometry("1350x900")

    # Load background image for the new window
        background_image = Image.open("final_page.png")  # Replace "background_image.png" with your image file
        background_image = ImageTk.PhotoImage(background_image)

    # Create a Canvas to display the background image
        canvas = tk.Canvas(reservation_list_window, width=1350, height=900)
        canvas.pack()
        canvas.create_image(0, 0, anchor=tk.NW, image=background_image)


   
 # Create a treeview to display the reservation list
       # reservation_tree = ttk.Treeview(reservation_list_window, columns=("Name", "Table", "Phone", "Time", "Date"),
                 #                   show="headings")

    # Define column headings
        #reservation_tree.heading("Name", text="Name")
      #  reservation_tree.heading("Table", text="Table")
       # reservation_tree.heading("Phone", text="Phone")
       # reservation_tree.heading("Time", text="Time")
       # reservation_tree.heading("Date", text="Date")

    # Retrieve data from the database and populate the treeview
      #  cursor.execute("SELECT `username`, `table_id`, `phone`, `time`, `date` FROM `reservation`")
       # result = cursor.fetchall()

       # for row in result:
          #  reservation_tree.insert("", "end", values=row)

        # Place the treeview in your window
       # reservation_tree.pack()

        # Create a treeview to display the reservation list
        reservation_tree = ttk.Treeview(reservation_list_window, columns=("Name", "Table", "Phone", "Time", "Date"),
                                        show="headings", style="Custom.Treeview")

        # Define column headings
        reservation_tree.heading("Name", text="Name")
        reservation_tree.heading("Table", text="Table")
        reservation_tree.heading("Phone", text="Phone")
        reservation_tree.heading("Time", text="Time")
        reservation_tree.heading("Date", text="Date")

        # Set the background color for the entire table values
        reservation_tree.tag_configure("Custom.Treeview.Values", background='#FFF5E3')

        # Configure style to increase the font size for values
        style = ttk.Style()
        style.configure("Custom.Treeview.Heading", font=("Helvetica", 14))
        style.configure("Custom.Treeview.Values", font=("Helvetica", 14))  # Change 14 to your desired font size

        # Retrieve data from the database and populate the treeview
        cursor.execute("SELECT `username`, `table_id`, `phone`, `time`, `date` FROM `reservation`")
        result = cursor.fetchall()

        for row in result:
            # Center align the values
            reservation_tree.insert("", "end", values=row, tags=("Custom.Treeview.Values"))

        # Place the treeview in your window
        reservation_tree.pack()

    # Center the Treeview on the screen
        reservation_tree.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

    # Add a refresh button
        refresh_button = tk.Button(reservation_list_window, text="Refresh", command=lambda: self.refresh_reservation_list(reservation_tree),
                            width=9, height=2, font=("Helvetica", 12), bg='#FFF5E3')
        refresh_button.place(relx=0.12, rely=0.08, anchor=tk.W)

    # Add a back button
        back_button = tk.Button(reservation_list_window, text="Back", command=reservation_list_window.destroy, width=9,
                        height=2, font=("Helvetica", 12), bg='#FFF5E3')
        back_button.place(relx=0.03, rely=0.08, anchor=tk.W)

        reservation_list_window.mainloop()

def refresh_reservation_list(self, reservation_tree):
    # Refresh the reservation list by updating the data from the database
    cursor.execute("SELECT `username`, `table_id`, `phone`, `time`, `date` FROM `reservation`")
    result = cursor.fetchall()

    # Clear existing data in the treeview
    reservation_tree.delete(*reservation_tree.get_children())

    # Populate the treeview with updated data
    for row in result:
        reservation_tree.insert("", "end", values=row)
if __name__ == "__main__":
    # Create an instance of the Restaurant class
    restaurant = Restaurant()
    # Create an instance of the RestaurantReservationGUI class
    gui = RestaurantReservationGUI(restaurant)

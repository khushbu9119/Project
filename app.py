from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_from_directory
from werkzeug.utils import secure_filename
import os

import config
import database

# ===========================
# Flask App Configuration
# ===========================

app = Flask(__name__)

app.secret_key = config.SECRET_KEY
app.config['UPLOAD_FOLDER'] = config.UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = config.MAX_CONTENT_LENGTH


# ===========================
# Helper Function
# ===========================

def allowed_file(filename):
    """
    Check whether uploaded file has an allowed extension.
    """
    return (
        "." in filename and
        filename.rsplit(".", 1)[1].lower() in config.ALLOWED_EXTENSIONS
    )


# ===========================
# Home Page
# ===========================

@app.route("/")
def home():
    return render_template("index.html")


# ===========================
# Report Lost Item Page
# ===========================

@app.route("/report-lost")
def report_lost():
    return render_template(
        "report_lost.html",
        categories=config.CATEGORIES
    )


# ===========================
# Report Found Item Page
# ===========================

@app.route("/report-found")
def report_found():
    return render_template(
        "report_found.html",
        categories=config.CATEGORIES
    )


# ===========================
# Search Page
# ===========================

@app.route("/search")
def search():
    return render_template("search.html")


# ===========================
# Dashboard
# ===========================

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# ===========================
# Item Details
# ===========================

@app.route("/item/<int:item_id>")
def item_details(item_id):
    return render_template(
        "details.html",
        item_id=item_id
    )



#-------------------------------------------------------PART -2-----------------------------------------------------------------


# ==========================================
# API : Create New Item
# ==========================================

@app.route("/api/items", methods=["POST"])
def create_item():

    try:

        item_type = request.form.get("type", "lost").lower()
        title = request.form.get("title")
        description = request.form.get("description")
        category = request.form.get("category")
        location = request.form.get("location")
        date = request.form.get("date")
        contact = request.form.get("contact")

        filename = None

        photo = request.files.get("photo")

        if photo and photo.filename != "":

            if allowed_file(photo.filename):

                filename = secure_filename(photo.filename)

                photo.save(
                    os.path.join(
                        app.config["UPLOAD_FOLDER"],
                        filename
                    )
                )

        connection = database.get_connection()
        cursor = connection.cursor(dictionary=True)

        if item_type == "lost":

            sql = """
            INSERT INTO lost_items
            (
                item_name,
                category,
                description,
                location,
                lost_date,
                image,
                contact_phone
            )

            VALUES
            (%s,%s,%s,%s,%s,%s,%s)
            """

        else:

            sql = """
            INSERT INTO found_items
            (
                item_name,
                category,
                description,
                location,
                found_date,
                image,
                contact_phone
            )

            VALUES
            (%s,%s,%s,%s,%s,%s,%s)
            """

        values = (
            title,
            category,
            description,
            location,
            date,
            filename,
            contact
        )

        cursor.execute(sql, values)

        connection.commit()

        item_id = cursor.lastrowid

        cursor.close()
        connection.close()

        return jsonify({

            "success": True,
            "_id": item_id

        })

    except Exception as e:

        return jsonify({

            "success": False,
            "error": str(e)

        }),500


# ==========================================
# API : Get All Items
# ==========================================



@app.route("/api/items", methods=["GET"])
def get_items():

    try:

        item_type = request.args.get("type","all").lower()
        search = request.args.get("search","")

        connection = database.get_connection()

        cursor = connection.cursor(dictionary=True)

        items = []

        if item_type in ["all","lost"]:

            sql = """
            SELECT
            id,
            item_name,
            category,
            description,
            location,
            lost_date,
            image,
            contact_phone,
            status
            FROM lost_items
            """

            if search:

                sql += " WHERE item_name LIKE %s"

                cursor.execute(sql,("%"+search+"%",))

            else:

                cursor.execute(sql)

            rows = cursor.fetchall()

            for row in rows:

                items.append({

                    "_id":row["id"],

                    "type":"lost",

                    "title":row["item_name"],

                    "category":row["category"],

                    "description":row["description"],

                    "location":row["location"],

                    "date":str(row["lost_date"]),

                    "contact":row["contact_phone"],

                    "photoUrl":"/uploads/"+row["image"] if row["image"] else None

                })

        if item_type in ["all","found"]:

            sql = """
            SELECT
            id,
            item_name,
            category,
            description,
            location,
            found_date,
            image,
            contact_phone,
            status
            FROM found_items
            """

            if search:

                sql += " WHERE item_name LIKE %s"

                cursor.execute(sql,("%"+search+"%",))

            else:

                cursor.execute(sql)

            rows = cursor.fetchall()

            for row in rows:

                items.append({

                    "_id":row["id"],

                    "type":"found",

                    "title":row["item_name"],

                    "category":row["category"],

                    "description":row["description"],

                    "location":row["location"],

                    "date":str(row["found_date"]),

                    "contact":row["contact_phone"],

                    "photoUrl":"/uploads/"+row["image"] if row["image"] else None

                })

        cursor.close()

        connection.close()

        return jsonify(items)

    except Exception as e:

        return jsonify({"error":str(e)}),500


# ==========================================
# Show Uploaded Images
# ==========================================

@app.route("/uploads/<path:filename>")
def uploaded_file(filename):

    return send_from_directory(

        app.config["UPLOAD_FOLDER"],

        filename

    )





#-------------------------------------------------------------------PART-3----------------------------------------------------------------------


# ==========================================
# API : Mark Item as Resolved
# ==========================================

@app.route("/api/items/<int:item_id>/resolve", methods=["PATCH"])
def resolve_item(item_id):

    try:

        connection = database.get_connection()
        cursor = connection.cursor(dictionary=True)

        # Check Lost Items
        cursor.execute(
            "SELECT id FROM lost_items WHERE id=%s",
            (item_id,)
        )

        lost = cursor.fetchone()

        if lost:

            cursor.execute(

                """
                UPDATE lost_items

                SET status='Claimed'

                WHERE id=%s
                """,

                (item_id,)
            )

            connection.commit()

            cursor.close()
            connection.close()

            return jsonify({

                "success":True,

                "message":"Lost Item Marked as Claimed"

            })


        # Check Found Items

        cursor.execute(

            "SELECT id FROM found_items WHERE id=%s",

            (item_id,)
        )

        found = cursor.fetchone()

        if found:

            cursor.execute(

                """
                UPDATE found_items

                SET status='Claimed'

                WHERE id=%s
                """,

                (item_id,)
            )

            connection.commit()

            cursor.close()
            connection.close()

            return jsonify({

                "success":True,

                "message":"Found Item Marked as Claimed"

            })


        cursor.close()
        connection.close()

        return jsonify({

            "success":False,

            "message":"Item Not Found"

        }),404


    except Exception as e:

        return jsonify({

            "success":False,

            "error":str(e)

        }),500


# ==========================================
# 404 Error
# ==========================================

@app.errorhandler(404)
def page_not_found(error):

    return jsonify({

        "success":False,

        "message":"Page Not Found"

    }),404


# ==========================================
# 500 Error
# ==========================================

@app.errorhandler(500)
def internal_error(error):

    return jsonify({

        "success":False,

        "message":"Internal Server Error"

    }),500


if __name__ == "__main__":
    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )
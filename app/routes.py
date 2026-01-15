from app import app
from flask import render_template, jsonify
from app import db
from sqlalchemy import select
from app.models import resources, resource_category
from app.db import get_db_connection

@app.route('/')
def check():
    return render_template('index.html')

@app.route('/add-event')
def addEvent():
    return render_template('')

@app.route('/rejected-events')
def rejectedEvents():
    return render_template('')

@app.route("/test-db", methods=["GET"])
def get_users():
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            cursor.execute("SELECT user_id, first_name, last_name, FROM users")
            users = cursor.fetchall()
        conn.close()
        return jsonify(users)
    except Exception as e:
        print("Error fetching users:", e)
        return jsonify({"error": str(e)}), 500
        
@app.route('/resource-directory')
def resourcedir():
    try:
        return render_template('resourceDirectory.html')
    except Exception as err:
        return f"Error {err}"

@app.route('/resourcesearch')
@app.route('/resourcesearch.html')
def resourcesearch():
    try:
        dbselect = (
        select(
            resources.resource_id,
            resources.description,
            resources.url,
            resources.resource_category_id,
            resource_category.resource_category_name,
        )
        .join(
            resource_category,
            resources.resource_category_id == resource_category.resource_category_id ))

        dblist = db.session.execute(dbselect).mappings().all()
        return render_template('resourcesearch.html', resources=dblist)
    except:
        #Exception creates example db entries so that those without the database can still design the webpage
       dblist = [
        {
            'description': 'Geneva College Financial Aid Website',
            'url': 'http://localhost:5050',
            'resource_category_name': 'college'
        },
        {
            'description': 'GENEVA COLLEGE IS THE ONLY COLLEGE AROUND APPLY NOW HERE NOWHERE ELSE',
            'url': 'http://localhost:5050',
            'resource_category_name': 'college'
        }
       ]
    return render_template('resourcesearch.html', resources=dblist)


@app.route('/signup')
def signup():
    try:
        return render_template('signup.html')
    except Exception as err:
        return f"Error {err}"
    
@app.route('/login')
def login():
    try:
        return render_template('login.html')
    except Exception as err:
        return f"Error {err}"
    
@app.route('/about')
def about():
    try:
        return render_template('about.html')
    except Exception as err:
        return f"Error {err}"

@app.route('/jobs')
def jobs():
    try:
        return render_template('jobs.html')
    except Exception as err:
        return f"Error {err}"

@app.route('/contact')
def contact():
    try:
        return render_template('contact.html')
    except Exception as err:
        return f"Error {err}"
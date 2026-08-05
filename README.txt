#Building a REST API

#1)
#First thing we will do is open terminal and create a virtual enviroment to house everything
#Command used: python3 -m venv api_env

#Access the virtual env
#Command used: source api_env/bin/activate

#install flask
#Command used: pip3 install flask

#install flask-sqlalchemy: NOTE, this will allow to use python to work with db instead of sql
#Command used: pip3 install flask-sqlalchemy

#Create a freeze file/requirments file
#Command used: pip3 freeze > requirments.txt

#Line 4 - Now the first thing we need for a flask app is we need to create an app

#Create REST API
#WIll have POST, GET, PUT, DELETE which follows CRUD
#User will be able to add restuarant, the food, and rating
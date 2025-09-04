from flask import flask,request,jsonify
from flask_sqlalchemy import SQAlchemy
from flask_cours import CORS
from config import SQLALCHEMY_DATABASE_URI

app = flask (_name_)

CORS (app,resources= {r"/*":{"origins":"*"}})

app.config['SQLALCHEMY_DATABASE_URI']=SQLALCHEMY_DATABASE_URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

db = SQLAlachemy(App)

class Productos(db.Model):
 _tablename_= 'productos'

id = db.column (db.Interger,primary_key=true)
nombre = db.column (db.String,(100),nullnable=False)
precio = db.column (db.Float,nullnable=False)

def to_dict (self):
 return{
   'id':self.id,
   'nombre':self.nombre,
    'precio':self.precio,
 }
 
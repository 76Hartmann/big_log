import os
from flask import *
import time

app = Flask(__name__)

@app.route("/", methods = ['GET', 'POST'])
def index():
  try:
    if request.method == 'POST':
      id_usuario = request.form['id_usuario']
      seccion = request.form['seccion']
      estado = request.form.get('estado', 'sin_estado')
      detalle = request.form['detalle']
      guardar_csv(id_usuario, seccion, estado, detalle)
      return redirect(url_for('mostrar_resultados'))
  except:
    print("Error al procesar")
  return render_template('index.html')

def guardar_csv(a, b, c, d):
  try:
    e = time.strftime("%Y-%m-%d %H:%M:%S")
    archivo = open("log.csv", "a")
    archivo.write(f"{e};{a};{b};{c};{d}\n")
    archivo.close()
  except:
    print("Error al guardar el archivo")

@app.route("/resultados")
def mostrar_resultados():
  datos = []
  try:
    archivo = open("log.csv", "r")
    for linea in archivo:
      datos.append(linea.strip().split(";"))
    archivo.close()
  except:
    print("Error al leer el archivo")
  return render_template("resultado.html", datos=datos)

def main():
  app.run()

if __name__ == "__main__":
  main()

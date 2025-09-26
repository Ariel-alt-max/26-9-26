from flask import Flask

app = Flask(__name__)

@app.route('/')
def hola_mundo():
    mensaje = "<h1>pagina de inicio</h1>"
    mensaje += "<ul>"
    mensaje += "<h2> Acerca de http://127.0.0.1:5000/misdatos</h2>"
    mensaje += "<h2> Tema 1 http://127.0.0.1:5000/mendevil</h2>"
    mensaje += "<h2> Tema 2 http://127.0.0.1:5000/natanael</h2>"
    mensaje += "</ul>"
    return mensaje

@app.route("/datos")
def dato():
    mensaje = "<h1> Ortega Ramirez Ariel Emilio </h1>"
    mensaje += "<h2> Grupo: 3D </h2"
    mensaje += "<h2> num.control: 24308060610041</h2>"
    mensaje += "<h2> Especialidad: Programación</h2>"
    return mensaje

@app.route("/mendevil")
def tema():
    mensaje = "<h1> victor mendevil</h1>"
    mensaje += "<h4>Víctor Mendivil es un cantante y compositor mexicano de corridos tumbados y música urbana, nacido en Hermosillo, Sonora, el 26 de diciembre de 2005. Ganó reconocimiento en 2023 con el sencillo Hong Kong en colaboración con Óscar Maydon y Alemán. Su música se caracteriza por fusiones de corridos tumbados, rap y trap, con letras que abordan el lujo y los desafíos de la vida. Es nieto de Serapio Ramírez, fundador de Grupo Laberinto. .</h4>"
    return mensaje

@app.route("/natanael cano")
def tema2():
    mensaje = "<h1> natanael cano </h1>"
    mensaje += "<h3>Natanael Cano es un cantante y compositor de corridos tumbados nacido en Hermosillo, Sonora, el 27 de marzo de 2001, reconocido por ser uno de los pioneros de este género que fusiona el regional mexicano con el hip-hop y el trap. Comenzó su carrera musical en 2018, y su fama despegó con el remix de su canción Soy el Diablo junto a Bad Bunny en 2019, consolidándose con el álbum Corridos Tumbados. </h3>"
    return mensaje

if __name__ =='__main__':
    app.run(debug=True)
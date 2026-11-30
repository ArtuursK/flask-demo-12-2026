
from flask import Flask, request, jsonify
import mysql.connector
import json

app = Flask(__name__)

#http://localhost:5000/filter/data?datums_no=2026-11-16+12:00:00&datums_lidz=2026-11-16+12:55:00
#http://localhost:5000/filter/data?datums_no=2026-11-06+11:22:00&datums_lidz=2026-11-10+11:22:00
@app.route('/filter/data', methods=['GET'])
def filter_sensor_data():
    datums1 = request.args["datums_no"]
    datums2 = request.args["datums_lidz"]
    print("\n" + datums1)
    print("\n" + datums2)
    #return datums1 + " " + datums2
    mydb = mysql.connector.connect(
        host="datubaze2",
        user="root",
        password="root",
        database="mydb",
        port="3306"
    )
    mycursor = mydb.cursor()
    sql = ("SELECT * FROM mydb.sensoru_dati "
    "where merijuma_laiks between %s and %s;")
    val = (datums1, datums2)
    mycursor.execute(sql, val)
    result = mycursor.fetchall()
    return result

#{
# "datums_no":"2026-11-16 12:00:00",
# "datums_lidz":""}
@app.route('/filter/data', methods=['POST'])
def filter_post_sensor_data():
    req_body = request.get_json()
    datums1 = req_body.get("datums_no")
    datums2 = req_body.get("datums_lidz")
    mydb = mysql.connector.connect(
        host="10.152.33.44",
        user="root",
        password="root",
        database="mydb",
        port="3308"
    )
    mycursor = mydb.cursor()
    sql = ("SELECT * FROM mydb.sensoru_dati "
           "where merijuma_laiks between %s and %s;")
    val = (datums1, datums2)
    mycursor.execute(sql, val)
    result = mycursor.fetchall()
    return result


#
# @app.route('/sensor/data', methods=['POST'])
# def receive_sensor_data():
#     data = request.get_json()
#     print(data)
#
#     mydb = mysql.connector.connect(
#         host="datubaze2",
#         user="root",
#         password="root",
#         database="mydb",
#         port="3306"
#     )
#
#     mycursor = mydb.cursor()
#
#     # {'light': 410.05, 'temperature': 21.57, 'humidity': 99.99}
#     for sensors, merijums in data.items():
#         print(sensors, merijums)
#         sql = "INSERT INTO sensoru_dati (sensora_nosaukums, merijums) VALUES (%s, %s)"
#         val = (sensors, merijums)
#         mycursor.execute(sql, val)
#
#     mydb.commit()
#
#     print(mycursor.rowcount, "record inserted.")
#
#     return jsonify({
#         "status": "success",
#         "received": data
#     }), 200
#


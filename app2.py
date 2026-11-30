
from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

# http://10.152.33.44:5000/filter/data?datums_no=2026-11-06%11:22:00&datums_lidz=2026-11-10%11:22:00
@app.route('/filter/data', methods=['GET'])
def filter_sensor_data():
    datums1 = request.args["datums_no"]
    datums2 = request.args["datums_lidz"]
    return datums1 + datums2
    #
    # data = request.get_json()
    # print(data)
    #
    # mydb = mysql.connector.connect(
    #     host="datubaze2",
    #     user="root",
    #     password="root",
    #     database="mydb",
    #     port="3306"
    # )
    #
    # mycursor = mydb.cursor()
    #
    # # {'light': 410.05, 'temperature': 21.57, 'humidity': 99.99}
    # for sensors, merijums in data.items():
    #     print(sensors, merijums)
    #     sql = "INSERT INTO sensoru_dati (sensora_nosaukums, merijums) VALUES (%s, %s)"
    #     val = (sensors, merijums)
    #     mycursor.execute(sql, val)
    #
    # mydb.commit()
    #
    # print(mycursor.rowcount, "record inserted.")
    #
    #
    #
    #
    # return jsonify({
    #     "status": "success",
    #     "received": data
    # }), 200


#@app.route('/filter/data', methods=['POST'])
# TODO - paņemt no datubāzes norādītajā
#  intervālā esošos datus



@app.route('/sensor/data', methods=['POST'])
def receive_sensor_data():
    data = request.get_json()
    print(data)

    mydb = mysql.connector.connect(
        host="datubaze2",
        user="root",
        password="root",
        database="mydb",
        port="3306"
    )

    mycursor = mydb.cursor()

    # {'light': 410.05, 'temperature': 21.57, 'humidity': 99.99}
    for sensors, merijums in data.items():
        print(sensors, merijums)
        sql = "INSERT INTO sensoru_dati (sensora_nosaukums, merijums) VALUES (%s, %s)"
        val = (sensors, merijums)
        mycursor.execute(sql, val)

    mydb.commit()

    print(mycursor.rowcount, "record inserted.")

    return jsonify({
        "status": "success",
        "received": data
    }), 200



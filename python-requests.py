import requests

# result = requests.post("http://10.152.33.44:5000/filter/data",
#               json = {"datums_no":"2026-11-16 12:00:00",
#                "datums_lidz":"2026-11-16 13:00:00"})

# datums_no = "2026-12-01+12:00:00"
# datums_lidz = "2026-12-01+14:00:00"
# result = requests.get("http://10.152.33.44:5000"
#                       f"/filter/data?datums_no={datums_no}&datums_lidz={datums_lidz}")
# print(result.text)
# https://api.open-meteo.com/v1/forecast?latitude=56.946285&longitude=24.105078&current=temperature_2m,wind_speed_10m&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m

# TODO: Izveidot GET pieprasījumu uz api.open-meteo.com ar dažādiem parametriem

# TODO: No rezultāta atlasīt datus, piemēram,
#   temperatūru konkrētā laikā (iespējams lietotāja ievadītu)



result = requests.get("https://api.open-meteo.com/v1/forecast?latitude=56.946285&longitude=24.105078&current=temperature_2m,wind_speed_10m&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m")
atbilde = result.json()
#print(atbilde)
print("_______________________________________________________________________")
#print(atbilde["hourly"]["time"])

saraksts_ar_laikiem = atbilde["hourly"]["time"]
saraksts_ar_temperaturam = atbilde["hourly"]["temperature_2m"]
# print(saraksts_ar_laikiem[0]) iedot #1 elementu no saraksta
laiks_kurs_jamekle = "2026-12-01T00:00" # input("ievadi datumu")
#atradam = False
# for laiks in saraksts_ar_laikiem:
#     if laiks_kurs_jamekle == laiks:
#         atradam = True

#print(f"Vai vertiba atrasta? {laiks_kurs_jamekle in saraksts_ar_laikiem}")
if laiks_kurs_jamekle in saraksts_ar_laikiem:
    indekss = saraksts_ar_laikiem.index(laiks_kurs_jamekle)
    print(saraksts_ar_temperaturam[indekss])
else:
    print("Sads datums nav")








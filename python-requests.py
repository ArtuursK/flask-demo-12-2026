import requests

result = requests.post("http://10.152.33.44:5000/filter/data",
              json = {"datums_no":"2026-11-16 12:00:00",
               "datums_lidz":"2026-11-16 13:00:00"})

#requests.get()
print(result.text)








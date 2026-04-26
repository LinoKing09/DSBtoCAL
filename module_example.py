import dsbapi

dsbclient = dsbapi.DSBApi("256562", "V2017plan")
entries = dsbclient.fetch_entries()

for s in range(len(entries)):
  for i in range(len(entries[s])):
    print(entries[s][i]["day"])
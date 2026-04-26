import dsbapi
from config_manager import read as cfgr


dsbclient = dsbapi.DSBApi(cfgr("Kennung"), cfgr("Kennwort"))
entries = dsbclient.fetch_entries()

for s in range(len(entries)):
  for i in range(len(entries[s])):
    if (entries[s][i]["type"] == cfgr("Klasse")):
      print(entries[s][i])
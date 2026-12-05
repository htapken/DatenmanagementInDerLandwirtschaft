"""sensor_sim.py – simuliert 3 Bodenfeuchtesensoren (Zeit im Zeitraffer)."""
import json, random, time
from datetime import datetime, timedelta, timezone
import paho.mqtt.client as mqtt

random.seed(1)
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect("localhost", 1883)
client.loop_start()

start = datetime(2026, 5, 1, tzinfo=timezone.utc)
vwc = {1: 0.30, 2: 0.28, 3: 0.33}
for i in range(600):                                    # 600 x 10 min = 100 h
    ts = start + timedelta(minutes=10 * i)
    for s in (1, 2, 3):
        vwc[s] = min(0.5, max(0.1, vwc[s] + random.gauss(-0.0003, 0.002)))
        if s == 2 and 200 <= i < 260:                   # Ausfall: keine Meldung
            continue
        wert = vwc[s]
        if s == 3 and i >= 400:                         # Sensor hängt fest
            wert = 0.331
        if s == 1 and i == 300:                         # Ausreißer
            wert = 1.9
        client.publish(f"hof/hasetal/schlag{s}/bodenfeuchte/30cm",
                       json.dumps({"ts": ts.isoformat(), "vwc": round(wert, 4),
                                   "temp_c": round(12 + random.gauss(0, 0.3), 1)}), qos=1)
    if i == 100:                                        # defekte Nachricht
        client.publish("hof/hasetal/schlag1/bodenfeuchte/30cm", "{kaputt", qos=1)
    time.sleep(0.002)
client.publish("hof/hasetal/steuerung/ende", "1", qos=1).wait_for_publish()
client.loop_stop()

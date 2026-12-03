battery_levels = [100, 96, 91, 87, 80, 74, 69, 63, 58, 51]
temperatures_c = [18, 19, 21, 24, 28, 31, 36, 39, 34, 29]
commands = ["MOVE", "MOVE", "SCAN", "MOVE", "DRILL", "SCAN", "MOVE", "TRANSMIT", "MOVE"]
beacon = "S.O.S - MARS 7"

print("=" * 55)
print("MARS RESCUE: TELEMETRY BLACKOUT")
print("=" * 55)

print("\n[MISSION 1] RECONNECTION COUNTDOWN")
for t in range(30, -1, -5):
    print(t)
print("Contact window open!")

print("\n[MISSION 2] BATTERY FORENSICS")

measurement_count = 0
starting_battery = 0
final_battery = 0
total_battery_used = 0

for level in battery_levels:
    measurement_count += 1
    if measurement_count == 1:
        starting_battery = level

final_battery = battery_levels[len(battery_levels) - 1]

for i in range(1, measurement_count):
    drop = battery_levels[i - 1] - battery_levels[i]
    total_battery_used += drop

print("Battery measurements:", measurement_count)
print("Starting battery:", starting_battery, "%")
print("Final battery:", final_battery, "%")
print("Total battery used:", total_battery_used, "percentage points")

print("\n[MISSION 3] TEMPERATURE ALERT")

temperature_total = 0
average_temperature = 0.0
hot_readings = 0
highest_temperature = temperatures_c[0]
temp_count = 0

for temp in temperatures_c:
    temperature_total += temp
    temp_count += 1
    if temp >= 35:
        hot_readings += 1
    if temp > highest_temperature:
        highest_temperature = temp

average_temperature = temperature_total / temp_count

print("Average temperature:", round(average_temperature, 1), "C")
print("Readings at or above 35 C:", hot_readings)
print("Highest temperature:", highest_temperature, "C")

print("\n[MISSION 4] COMMAND LOG")

move_count = 0
scan_count = 0
drill_count = 0
transmit_count = 0

for cmd in commands:
    if cmd == "MOVE":
        move_count += 1
    elif cmd == "SCAN":
        scan_count += 1
    elif cmd == "DRILL":
        drill_count += 1
    elif cmd == "TRANSMIT":
        transmit_count += 1

print("MOVE:", move_count)
print("SCAN:", scan_count)
print("DRILL:", drill_count)
print("TRANSMIT:", transmit_count)

print("\n[MISSION 5] BEACON DECODE")

decoded = ""
for ch in beacon:
    if ch.isalnum():
        decoded += ch.upper()

print("Decoded beacon:", decoded)

print("\n[FINAL MISSION] ROVER STATUS")

mission_score = final_battery - hot_readings * 5
print("Mission score:", mission_score)

if mission_score >= 40:
    status = "ROVER STABLE"
else:
    status = "ROVER CRITICAL"

print("Rover status:", status)

print("\n[BONUS] LARGEST BATTERY DROP")

largest_drop = 0
drop_start = 0

for i in range(1, measurement_count):
    drop = battery_levels[i - 1] - battery_levels[i]
    if drop > largest_drop:
        largest_drop = drop
        drop_start = i

print("Largest drop =", largest_drop, "points; it first occurs between readings", drop_start, "and", drop_start + 1)

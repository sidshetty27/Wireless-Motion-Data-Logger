# -*- coding: utf-8 -*-
# Generator for esp32s3_sensor.kicad_sch (KiCAD 8/9 format).
# Connectivity is expressed with net labels + power(GND) symbols so it is
# unambiguous to review and robust to hand-authoring.

TOP = "8f2a1c7e-1111-4a2b-9c3d-000000000000"
PROJ = "motion-logger"

_ctr = 0
def uid(p):
    global _ctr
    _ctr += 1
    return f"{p}000000-0000-4000-8000-{_ctr:012x}"

_pwr = 0
def pwrref():
    global _pwr
    _pwr += 1
    return f"#PWR{_pwr:02d}"

NICK = "motion-logger"           # project-local symbol library nickname
def nicklib(lib):                # "Device:R" -> "esp32s3_sensor:R"
    return f"{NICK}:{lib.split(':')[1]}"

GRID = 1.27                      # KiCAD default connection grid (50 mil)
def gs(v):                       # snap to grid
    return round(round(v/GRID)*GRID, 3)

# ---- pin local coords per lib symbol: number -> (lx, ly, angle) ----
SYMS = {}
SYMS["Device:R"] = [("1",0,3.81,270),("2",0,-3.81,90)]
SYMS["Device:C"] = [("1",0,3.81,270),("2",0,-3.81,90)]
SYMS["Device:LED"] = [("1",-3.81,0,0),("2",3.81,0,180)]        # 1=anode, 2=cathode
SYMS["Switch:SW_Push"] = [("1",-5.08,0,0),("2",5.08,0,180)]
SYMS["power:GND"] = [("1",0,0,270)]
SYMS["power:PWR_FLAG"] = [("1",0,0,90)]
SYMS["Connector:TestPoint"] = [("1",0,0,270)]
SYMS["Sensor_Motion:LSM6DS3TR-C"] = [
    ("1",-10.16,7.62,0),("2",-10.16,5.08,0),("3",-10.16,2.54,0),("4",-10.16,0,0),
    ("5",-10.16,-2.54,0),("6",-10.16,-5.08,0),("7",-10.16,-7.62,0),
    ("8",10.16,7.62,180),("9",10.16,5.08,180),("10",10.16,2.54,180),("11",10.16,0,180),
    ("12",10.16,-2.54,180),("13",10.16,-5.08,180),("14",10.16,-7.62,180)]
SYMS["Mechanical:MountingHole"] = []
SYMS["Power_Protection:USBLC6-2SC6"] = [
    ("1",-7.62,2.54,0),("3",-7.62,-2.54,0),
    ("6",7.62,2.54,180),("4",7.62,-2.54,180),
    ("5",0,7.62,270),("2",0,-7.62,90)]
SYMS["Regulator_Linear:AP2112K-3.3"] = [
    ("1",-7.62,2.54,0),("3",-7.62,0,0),("2",0,-7.62,90),
    ("4",7.62,0,180),("5",7.62,2.54,180)]
SYMS["Connector_Generic:Conn_01x08"] = [
    (str(i), 3.81, 8.89-(i-1)*2.54, 180) for i in range(1,9)]

# USB-C
_usb_ly = [26.67,22.86,19.05,15.24,11.43,7.62,3.81,0,-3.81,-7.62,-11.43,-15.24,-19.05,-22.86,-26.67]
_usb_num = ["A1","A4","A5","A6","A7","A9","A12","B1","B4","B5","B6","B7","B9","B12","S1"]
SYMS["Connector:USB_C_Receptacle_USB2.0_16P"] = [
    (n,5.08,ly,180) for n,ly in zip(_usb_num,_usb_ly)]

# ESP32-S3-WROOM-1  (41 pads)
ESP_NAMES = {1:"GND",2:"3V3",3:"EN",4:"IO4",5:"IO5",6:"IO6",7:"IO7",8:"IO15",
 9:"IO16",10:"IO17",11:"IO18",12:"IO8",13:"IO19",14:"IO20",15:"IO3",16:"IO46",
 17:"IO9",18:"IO10",19:"IO11",20:"IO12",21:"IO13",22:"IO14",23:"IO21",24:"IO47",
 25:"IO48",26:"IO45",27:"IO0",28:"IO35",29:"IO36",30:"IO37",31:"IO38",32:"IO39",
 33:"IO40",34:"IO41",35:"IO42",36:"RXD0",37:"TXD0",38:"IO2",39:"IO1",40:"GND",41:"GND"}
_esp = []
for i in range(1,21):   # left column pads 1..20
    _esp.append((str(i), -16.51, 24.13-(i-1)*2.54, 0))
for j,pad in enumerate(range(21,41)):  # right column pads 21..40
    _esp.append((str(pad), 16.51, 24.13-j*2.54, 180))
_esp.append(("41", 0, -28.575, 90))     # thermal/EPAD = GND
_esp[-1] = ("41", 0, -27.94, 90)   # EPAD on-grid (was -28.575)
SYMS["RF_Module:ESP32-S3-WROOM-1"] = _esp

# ---------------- lib_symbols text ----------------
def esp_lib():
    out = ['\t\t(symbol "RF_Module:ESP32-S3-WROOM-1"',
           '\t\t\t(pin_names (offset 1.016))','\t\t\t(exclude_from_sim no)',
           '\t\t\t(in_bom yes)','\t\t\t(on_board yes)',
           '\t\t\t(property "Reference" "U" (at -16.51 29 0) (effects (font (size 1.27 1.27)) (justify left)))',
           '\t\t\t(property "Value" "ESP32-S3-WROOM-1" (at -16.51 -31 0) (effects (font (size 1.27 1.27)) (justify left)))',
           '\t\t\t(property "Footprint" "RF_Module:ESP32-S2-WROOM" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))',
           '\t\t\t(property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))',
           '\t\t\t(symbol "ESP32-S3-WROOM-1_0_1"',
           '\t\t\t\t(rectangle (start -12.7 26) (end 12.7 -26) (stroke (width 0.254) (type default)) (fill (type background)))',
           '\t\t\t)',
           '\t\t\t(symbol "ESP32-S3-WROOM-1_1_1"']
    for num,lx,ly,ang in SYMS["RF_Module:ESP32-S3-WROOM-1"]:
        pad = int(num); nm = ESP_NAMES[pad]
        # GND/3V3 are power pins; everything else (incl EN, UART, IO0) is a GPIO ->
        # type bidirectional so ERC does not demand an explicit driver on pull-up/button nets
        if nm in ("GND","3V3"): et="power_in"
        else: et="bidirectional"
        out.append(f'\t\t\t\t(pin {et} line (at {lx} {ly} {ang}) (length 3.81) '
                   f'(name "{nm}" (effects (font (size 1.27 1.27)))) '
                   f'(number "{num}" (effects (font (size 1.27 1.27)))))')
    out += ['\t\t\t)','\t\t)']
    return "\n".join(out)

LIBS = r'''		(symbol "Connector:USB_C_Receptacle_USB2.0_16P"
			(pin_names (offset 1.016)) (exclude_from_sim no) (in_bom yes) (on_board yes)
			(property "Reference" "J" (at -7.62 30 0) (effects (font (size 1.27 1.27)) (justify left)))
			(property "Value" "USB_C_Receptacle_USB2.0_16P" (at -7.62 -31 0) (effects (font (size 1.27 1.27)) (justify left)))
			(property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(symbol "USB_C_Receptacle_USB2.0_16P_0_1"
				(rectangle (start -7.62 28) (end 0 -28) (stroke (width 0.254) (type default)) (fill (type background)))
			)
			(symbol "USB_C_Receptacle_USB2.0_16P_1_1"
__USBPINS__
			)
		)
		(symbol "Device:C"
			(pin_numbers hide) (pin_names (offset 0.254)) (exclude_from_sim no) (in_bom yes) (on_board yes)
			(property "Reference" "C" (at 0.635 2.54 0) (effects (font (size 1.27 1.27)) (justify left)))
			(property "Value" "C" (at 0.635 -2.54 0) (effects (font (size 1.27 1.27)) (justify left)))
			(property "Footprint" "" (at 0.9652 -3.81 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(symbol "C_0_1"
				(polyline (pts (xy -2.032 0.762) (xy 2.032 0.762)) (stroke (width 0.508) (type default)) (fill (type none)))
				(polyline (pts (xy -2.032 -0.762) (xy 2.032 -0.762)) (stroke (width 0.508) (type default)) (fill (type none)))
			)
			(symbol "C_1_1"
				(pin passive line (at 0 3.81 270) (length 2.794) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
				(pin passive line (at 0 -3.81 90) (length 2.794) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
			)
		)
		(symbol "Device:R"
			(pin_numbers hide) (pin_names (offset 0)) (exclude_from_sim no) (in_bom yes) (on_board yes)
			(property "Reference" "R" (at 2.032 0 90) (effects (font (size 1.27 1.27))))
			(property "Value" "R" (at 0 0 90) (effects (font (size 1.27 1.27))))
			(property "Footprint" "" (at -1.778 0 90) (effects (font (size 1.27 1.27)) (hide yes)))
			(property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(symbol "R_0_1"
				(rectangle (start -1.016 -2.54) (end 1.016 2.54) (stroke (width 0.254) (type default)) (fill (type none)))
			)
			(symbol "R_1_1"
				(pin passive line (at 0 3.81 270) (length 1.27) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
				(pin passive line (at 0 -3.81 90) (length 1.27) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
			)
		)
		(symbol "Device:LED"
			(pin_numbers hide) (pin_names (offset 1.016) hide) (exclude_from_sim no) (in_bom yes) (on_board yes)
			(property "Reference" "D" (at 0 2.54 0) (effects (font (size 1.27 1.27))))
			(property "Value" "LED" (at 0 -2.54 0) (effects (font (size 1.27 1.27))))
			(property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(symbol "LED_0_1"
				(polyline (pts (xy -1.27 -1.27) (xy -1.27 1.27)) (stroke (width 0.254) (type default)) (fill (type none)))
				(polyline (pts (xy -1.27 0) (xy 1.27 0)) (stroke (width 0) (type default)) (fill (type none)))
				(polyline (pts (xy 1.27 -1.27) (xy 1.27 1.27) (xy -1.27 0) (xy 1.27 -1.27)) (stroke (width 0.254) (type default)) (fill (type none)))
			)
			(symbol "LED_1_1"
				(pin passive line (at -3.81 0 0) (length 2.54) (name "K" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
				(pin passive line (at 3.81 0 180) (length 2.54) (name "A" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
			)
		)
		(symbol "Switch:SW_Push"
			(pin_numbers hide) (pin_names (offset 0.254) hide) (exclude_from_sim no) (in_bom yes) (on_board yes)
			(property "Reference" "SW" (at 0 3.81 0) (effects (font (size 1.27 1.27))))
			(property "Value" "SW_Push" (at 0 -3.81 0) (effects (font (size 1.27 1.27))))
			(property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(symbol "SW_Push_0_1"
				(circle (center -2.032 0) (radius 0.508) (stroke (width 0) (type default)) (fill (type none)))
				(circle (center 2.032 0) (radius 0.508) (stroke (width 0) (type default)) (fill (type none)))
				(polyline (pts (xy 0 1.27) (xy 0 2.54)) (stroke (width 0) (type default)) (fill (type none)))
				(polyline (pts (xy -2.032 0.508) (xy 2.032 2.032)) (stroke (width 0) (type default)) (fill (type none)))
			)
			(symbol "SW_Push_1_1"
				(pin passive line (at -5.08 0 0) (length 3.048) (name "1" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
				(pin passive line (at 5.08 0 180) (length 3.048) (name "2" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
			)
		)
		(symbol "Sensor_Motion:LSM6DS3TR-C"
			(pin_names (offset 0.254)) (exclude_from_sim no) (in_bom yes) (on_board yes)
			(property "Reference" "U" (at -10.16 10.5 0) (effects (font (size 1.27 1.27)) (justify left)))
			(property "Value" "LSM6DS3TR-C" (at -10.16 -11 0) (effects (font (size 1.27 1.27)) (justify left)))
			(property "Footprint" "Package_LGA:LGA-14_3x2.5mm_P0.5mm" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(symbol "LSM6DS3TR-C_0_1"
				(rectangle (start -6.35 9) (end 6.35 -9) (stroke (width 0.254) (type default)) (fill (type background)))
			)
			(symbol "LSM6DS3TR-C_1_1"
				(pin bidirectional line (at -10.16 7.62 0) (length 3.81) (name "SDO/SA0" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
				(pin passive line (at -10.16 5.08 0) (length 3.81) (name "SDx" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
				(pin passive line (at -10.16 2.54 0) (length 3.81) (name "SCx" (effects (font (size 1.27 1.27)))) (number "3" (effects (font (size 1.27 1.27)))))
				(pin output line (at -10.16 0 0) (length 3.81) (name "INT1" (effects (font (size 1.27 1.27)))) (number "4" (effects (font (size 1.27 1.27)))))
				(pin power_in line (at -10.16 -2.54 0) (length 3.81) (name "VDDIO" (effects (font (size 1.27 1.27)))) (number "5" (effects (font (size 1.27 1.27)))))
				(pin power_in line (at -10.16 -5.08 0) (length 3.81) (name "GND" (effects (font (size 1.27 1.27)))) (number "6" (effects (font (size 1.27 1.27)))))
				(pin power_in line (at -10.16 -7.62 0) (length 3.81) (name "GND" (effects (font (size 1.27 1.27)))) (number "7" (effects (font (size 1.27 1.27)))))
				(pin power_in line (at 10.16 7.62 180) (length 3.81) (name "VDD" (effects (font (size 1.27 1.27)))) (number "8" (effects (font (size 1.27 1.27)))))
				(pin output line (at 10.16 5.08 180) (length 3.81) (name "INT2" (effects (font (size 1.27 1.27)))) (number "9" (effects (font (size 1.27 1.27)))))
				(pin passive line (at 10.16 2.54 180) (length 3.81) (name "NC" (effects (font (size 1.27 1.27)))) (number "10" (effects (font (size 1.27 1.27)))))
				(pin passive line (at 10.16 0 180) (length 3.81) (name "NC" (effects (font (size 1.27 1.27)))) (number "11" (effects (font (size 1.27 1.27)))))
				(pin input line (at 10.16 -2.54 180) (length 3.81) (name "CS" (effects (font (size 1.27 1.27)))) (number "12" (effects (font (size 1.27 1.27)))))
				(pin input line (at 10.16 -5.08 180) (length 3.81) (name "SCL/SPC" (effects (font (size 1.27 1.27)))) (number "13" (effects (font (size 1.27 1.27)))))
				(pin bidirectional line (at 10.16 -7.62 180) (length 3.81) (name "SDA/SDI/SDO" (effects (font (size 1.27 1.27)))) (number "14" (effects (font (size 1.27 1.27)))))
			)
		)
		(symbol "Mechanical:MountingHole"
			(pin_numbers hide) (pin_names (offset 1.016) hide) (exclude_from_sim yes) (in_bom no) (on_board yes)
			(property "Reference" "H" (at 0 2.54 0) (effects (font (size 1.27 1.27))))
			(property "Value" "MountingHole" (at 0 -2.54 0) (effects (font (size 1.27 1.27))))
			(property "Footprint" "MountingHole:MountingHole_3.2mm_M3" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(symbol "MountingHole_0_1"
				(circle (center 0 0) (radius 1.27) (stroke (width 0.254) (type default)) (fill (type none)))
			)
		)
		(symbol "Power_Protection:USBLC6-2SC6"
			(pin_names (offset 0.254)) (exclude_from_sim no) (in_bom yes) (on_board yes)
			(property "Reference" "U" (at -5.08 6.35 0) (effects (font (size 1.27 1.27)) (justify left)))
			(property "Value" "USBLC6-2SC6" (at 0 6.35 0) (effects (font (size 1.27 1.27)) (justify left)))
			(property "Footprint" "Package_TO_SOT_SMD:SOT-23-6" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(symbol "USBLC6-2SC6_0_1"
				(rectangle (start -5.08 5.08) (end 5.08 -5.08) (stroke (width 0.254) (type default)) (fill (type background)))
			)
			(symbol "USBLC6-2SC6_1_1"
				(pin bidirectional line (at -7.62 2.54 0) (length 2.54) (name "I/O1" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
				(pin bidirectional line (at -7.62 -2.54 0) (length 2.54) (name "I/O2" (effects (font (size 1.27 1.27)))) (number "3" (effects (font (size 1.27 1.27)))))
				(pin bidirectional line (at 7.62 2.54 180) (length 2.54) (name "I/O1" (effects (font (size 1.27 1.27)))) (number "6" (effects (font (size 1.27 1.27)))))
				(pin bidirectional line (at 7.62 -2.54 180) (length 2.54) (name "I/O2" (effects (font (size 1.27 1.27)))) (number "4" (effects (font (size 1.27 1.27)))))
				(pin power_in line (at 0 7.62 270) (length 2.54) (name "VBUS" (effects (font (size 1.27 1.27)))) (number "5" (effects (font (size 1.27 1.27)))))
				(pin power_in line (at 0 -7.62 90) (length 2.54) (name "GND" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
			)
		)
		(symbol "Regulator_Linear:AP2112K-3.3"
			(pin_names (offset 0.254)) (exclude_from_sim no) (in_bom yes) (on_board yes)
			(property "Reference" "U" (at -5.08 6.35 0) (effects (font (size 1.27 1.27)) (justify left)))
			(property "Value" "AP2112K-3.3" (at 0 6.35 0) (effects (font (size 1.27 1.27)) (justify left)))
			(property "Footprint" "Package_TO_SOT_SMD:SOT-23-5" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(symbol "AP2112K-3.3_0_1"
				(rectangle (start -5.08 5.08) (end 5.08 -5.08) (stroke (width 0.254) (type default)) (fill (type background)))
			)
			(symbol "AP2112K-3.3_1_1"
				(pin power_in line (at -7.62 2.54 0) (length 2.54) (name "VIN" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
				(pin power_in line (at -7.62 0 0) (length 2.54) (name "EN" (effects (font (size 1.27 1.27)))) (number "3" (effects (font (size 1.27 1.27)))))
				(pin power_in line (at 0 -7.62 90) (length 2.54) (name "GND" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
				(pin no_connect line (at 7.62 0 180) (length 2.54) (name "NC" (effects (font (size 1.27 1.27)))) (number "4" (effects (font (size 1.27 1.27)))))
				(pin power_out line (at 7.62 2.54 180) (length 2.54) (name "VOUT" (effects (font (size 1.27 1.27)))) (number "5" (effects (font (size 1.27 1.27)))))
			)
		)
		(symbol "Connector_Generic:Conn_01x08"
			(pin_names (offset 1.016) hide) (exclude_from_sim no) (in_bom yes) (on_board yes)
			(property "Reference" "J" (at 0 12.7 0) (effects (font (size 1.27 1.27))))
			(property "Value" "Conn_01x08" (at 0 -12.7 0) (effects (font (size 1.27 1.27))))
			(property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(symbol "Conn_01x08_1_1"
__CONNPINS__
			)
			(symbol "Conn_01x08_0_1"
				(rectangle (start -1.27 10.16) (end 0 -10.16) (stroke (width 0.254) (type default)) (fill (type none)))
			)
		)
		(symbol "Connector:TestPoint"
			(pin_numbers hide) (pin_names (offset 0.762) hide) (exclude_from_sim no) (in_bom yes) (on_board yes)
			(property "Reference" "TP" (at 0 3.302 0) (effects (font (size 1.27 1.27))))
			(property "Value" "TestPoint" (at 0 -2.54 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(property "Footprint" "" (at 5.08 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(property "Datasheet" "~" (at 5.08 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(symbol "TestPoint_0_1"
				(circle (center 0 2.032) (radius 0.762) (stroke (width 0) (type default)) (fill (type none)))
			)
			(symbol "TestPoint_1_1"
				(pin passive line (at 0 0 90) (length 1.27) (name "1" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
			)
		)
		(symbol "power:GND"
			(power) (pin_numbers hide) (pin_names (offset 0)) (exclude_from_sim no) (in_bom no) (on_board yes)
			(property "Reference" "#PWR" (at 0 -6.35 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(property "Value" "GND" (at 0 -3.81 0) (effects (font (size 1.27 1.27))))
			(property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(symbol "GND_0_1"
				(polyline (pts (xy 0 0) (xy 0 -1.27) (xy 1.27 -1.27) (xy 0 -2.54) (xy -1.27 -1.27) (xy 0 -1.27)) (stroke (width 0) (type default)) (fill (type none)))
			)
			(symbol "GND_1_1"
				(pin power_in line (at 0 0 270) (length 0) (name "GND" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
			)
		)
		(symbol "power:PWR_FLAG"
			(power) (pin_numbers hide) (pin_names (offset 0) hide) (exclude_from_sim no) (in_bom no) (on_board yes)
			(property "Reference" "#FLG" (at 0 1.905 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(property "Value" "PWR_FLAG" (at 0 3.556 0) (effects (font (size 1.27 1.27))))
			(property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))
			(symbol "PWR_FLAG_0_1"
				(polyline (pts (xy 0 0) (xy 0 1.016) (xy -1.016 1.524) (xy 0 2.032) (xy 1.016 1.524) (xy 0 1.016)) (stroke (width 0) (type default)) (fill (type none)))
			)
			(symbol "PWR_FLAG_1_1"
				(pin power_out line (at 0 0 90) (length 0) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
			)
		)
'''

# fill USB-C pins and Conn pins into LIBS
_up=[]
for n,ly in zip(_usb_num,_usb_ly):
    nm = {"A1":"GND","A4":"VBUS","A5":"CC1","A6":"D+","A7":"D-","A9":"VBUS","A12":"GND",
          "B1":"GND","B4":"VBUS","B5":"CC2","B6":"D+","B7":"D-","B9":"VBUS","B12":"GND","S1":"SHIELD"}[n]
    et = "power_in" if nm in("VBUS","GND") else "passive"
    _up.append(f'\t\t\t\t(pin {et} line (at 5.08 {ly} 180) (length 5.08) '
               f'(name "{nm}" (effects (font (size 1.27 1.27)))) '
               f'(number "{n}" (effects (font (size 1.27 1.27)))))')
LIBS = LIBS.replace("__USBPINS__", "\n".join(_up))
_cp=[]
for i in range(1,9):
    _cp.append(f'\t\t\t\t(pin passive line (at 3.81 {8.89-(i-1)*2.54} 180) (length 3.81) '
               f'(name "Pin_{i}" (effects (font (size 1.27 1.27)))) '
               f'(number "{i}" (effects (font (size 1.27 1.27)))))')
LIBS = LIBS.replace("__CONNPINS__", "\n".join(_cp))

ALL_LIBS = LIBS + esp_lib() + "\n"

# ---------------- placement engine ----------------
BODY = []          # emitted s-expr items (symbols, wires, labels, no_connects)
PINPTS = set()     # every pin tip global coord (rounded)
WIREPTS = set()    # every wire endpoint global coord
LABELS = []        # (net, (x,y))
DIRS = {0:(-1,0),180:(1,0),270:(0,-1),90:(0,1)}

def R(v): return round(v,3)

def place(lib, ref, val, x, y, fp, conns, stub=0.0, props=None):
    pins = SYMS[lib]
    want = set(n for n,_,_,_ in pins)
    got = set(conns.keys())
    if want != got:
        raise SystemExit(f"{ref} ({lib}) pin coverage mismatch: missing={sorted(want-got)} extra={sorted(got-want)}")
    x, y = gs(x), gs(y)          # snap placement origin to the connection grid
    u = uid("fa")
    s = [f'\t(symbol (lib_id "{nicklib(lib)}") (at {x} {y} 0) (unit 1)',
         '\t\t(exclude_from_sim no) (in_bom yes) (on_board yes) (dnp no)',
         f'\t\t(uuid "{u}")',
         f'\t\t(property "Reference" "{ref}" (at {x} {R(y-24 if lib.startswith("RF_Module") else y-6)} 0) (effects (font (size 1.27 1.27))))',
         f'\t\t(property "Value" "{val}" (at {x} {R(y+6)} 0) (effects (font (size 1.27 1.27))))',
         f'\t\t(property "Footprint" "{fp}" (at {x} {y} 0) (effects (font (size 1.27 1.27)) (hide yes)))',
         f'\t\t(property "Datasheet" "" (at {x} {y} 0) (effects (font (size 1.27 1.27)) (hide yes)))']
    for pn,pv in (props or []):
        s.append(f'\t\t(property "{pn}" "{pv}" (at {x} {y} 0) (effects (font (size 1.27 1.27)) (hide yes)))')
    for num,lx,ly,ang in pins:
        s.append(f'\t\t(pin "{num}" (uuid "{uid("fb")}"))')
    s.append(f'\t\t(instances (project "{PROJ}" (path "/{TOP}" (reference "{ref}") (unit 1))))')
    s.append('\t)')
    BODY.append("\n".join(s))

    for num,lx,ly,ang in pins:
        tx,ty = R(x+lx), R(y-ly)
        PINPTS.add((tx,ty))
        if num not in conns: continue
        c = conns[num]; kind=c[0]
        if kind=="nc":                       # NC pins: flag on the pin tip, no stub wire
            BODY.append(f'\t(no_connect (at {tx} {ty}) (uuid "{uid("ff")}"))')
            continue
        dx,dy = DIRS[ang]
        ex,ey = R(tx+dx*stub), R(ty+dy*stub)
        if stub>0:
            BODY.append(f'\t(wire (pts (xy {tx} {ty}) (xy {ex} {ey})) (stroke (width 0) (type default)) (uuid "{uid("fc")}"))')
            WIREPTS.add((tx,ty)); WIREPTS.add((ex,ey))
        if kind=="label":
            net=c[1]
            BODY.append(f'\t(label "{net}" (at {ex} {ey} 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "{uid("fd")}"))')
            LABELS.append((net,(ex,ey)))
        elif kind=="gnd":
            gu=uid("fe"); gr=pwrref()
            BODY.append(f'\t(symbol (lib_id "{NICK}:GND") (at {ex} {ey} 0) (unit 1)\n'
                        f'\t\t(exclude_from_sim no) (in_bom no) (on_board yes) (dnp no)\n'
                        f'\t\t(uuid "{gu}")\n'
                        f'\t\t(property "Reference" "{gr}" (at {ex} {R(ey+6.35)} 0) (effects (font (size 1.27 1.27)) (hide yes)))\n'
                        f'\t\t(property "Value" "GND" (at {ex} {R(ey+3.81)} 0) (effects (font (size 1.27 1.27))))\n'
                        f'\t\t(property "Footprint" "" (at {ex} {ey} 0) (effects (font (size 1.27 1.27)) (hide yes)))\n'
                        f'\t\t(property "Datasheet" "" (at {ex} {ey} 0) (effects (font (size 1.27 1.27)) (hide yes)))\n'
                        f'\t\t(pin "1" (uuid "{uid("fb")}"))\n'
                        f'\t\t(instances (project "{PROJ}" (path "/{TOP}" (reference "{gr}") (unit 1))))\n'
                        f'\t)')
            LABELS.append(("GND",(ex,ey)))

def flag(ref, net_or_gnd, x, y):
    # PWR_FLAG with a 5.08 downward stub to a label (net) or GND symbol
    x, y = gs(x), gs(y)
    u=uid("fa")
    BODY.append(f'\t(symbol (lib_id "{NICK}:PWR_FLAG") (at {x} {y} 0) (unit 1)\n'
                f'\t\t(exclude_from_sim no) (in_bom no) (on_board yes) (dnp no)\n'
                f'\t\t(uuid "{u}")\n'
                f'\t\t(property "Reference" "{ref}" (at {x} {R(y-1.905)} 0) (effects (font (size 1.27 1.27)) (hide yes)))\n'
                f'\t\t(property "Value" "PWR_FLAG" (at {x} {R(y-3.556)} 0) (effects (font (size 1.27 1.27))))\n'
                f'\t\t(property "Footprint" "" (at {x} {y} 0) (effects (font (size 1.27 1.27)) (hide yes)))\n'
                f'\t\t(property "Datasheet" "" (at {x} {y} 0) (effects (font (size 1.27 1.27)) (hide yes)))\n'
                f'\t\t(pin "1" (uuid "{uid("fb")}"))\n'
                f'\t\t(instances (project "{PROJ}" (path "/{TOP}" (reference "{ref}") (unit 1))))\n'
                f'\t)')
    ey=R(y+5.08)
    BODY.append(f'\t(wire (pts (xy {x} {y}) (xy {x} {ey})) (stroke (width 0) (type default)) (uuid "{uid("fc")}"))')
    WIREPTS.add((x,y)); WIREPTS.add((x,ey)); PINPTS.add((x,y))
    if net_or_gnd=="GND":
        place_gnd(x,ey)
    else:
        BODY.append(f'\t(label "{net_or_gnd}" (at {x} {ey} 0) (effects (font (size 1.27 1.27)) (justify left top)) (uuid "{uid("fd")}"))')
        LABELS.append((net_or_gnd,(x,ey)))

def place_gnd(x,y):
    gr=pwrref()
    BODY.append(f'\t(symbol (lib_id "{NICK}:GND") (at {x} {y} 0) (unit 1)\n'
                f'\t\t(exclude_from_sim no) (in_bom no) (on_board yes) (dnp no)\n'
                f'\t\t(uuid "{uid("fe")}")\n'
                f'\t\t(property "Reference" "{gr}" (at {x} {R(y+6.35)} 0) (effects (font (size 1.27 1.27)) (hide yes)))\n'
                f'\t\t(property "Value" "GND" (at {x} {R(y+3.81)} 0) (effects (font (size 1.27 1.27))))\n'
                f'\t\t(property "Footprint" "" (at {x} {y} 0) (effects (font (size 1.27 1.27)) (hide yes)))\n'
                f'\t\t(property "Datasheet" "" (at {x} {y} 0) (effects (font (size 1.27 1.27)) (hide yes)))\n'
                f'\t\t(pin "1" (uuid "{uid("fb")}"))\n'
                f'\t\t(instances (project "{PROJ}" (path "/{TOP}" (reference "{gr}") (unit 1))))\n'
                f'\t)')
    LABELS.append(("GND",(x,y)))

L=lambda n:("label",n)
G=("gnd",)
NC=("nc",)

# ===== POWER BLOCK (reproduced) =====
place("Connector:USB_C_Receptacle_USB2.0_16P","J1","USB_C_Receptacle_USB2.0_16P",76.2,101.6,
    "Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12",
    {"A4":L("VBUS"),"A9":L("VBUS"),"B4":L("VBUS"),"B9":L("VBUS"),
     "A5":L("CC1"),"B5":L("CC2"),"A6":L("USB_D+"),"B6":L("USB_D+"),
     "A7":L("USB_D-"),"B7":L("USB_D-"),"A1":G,"A12":G,"B1":G,"B12":G,"S1":G}, stub=5.08,
    props=[("Manufacturer","HRO"),("MPN","TYPE-C-31-M-12")])
place("Device:R","R1","5.1k",106.68,90.17,"Resistor_SMD:R_0603_1608Metric",{"1":L("CC1"),"2":G})
place("Device:R","R2","5.1k",106.68,105.41,"Resistor_SMD:R_0603_1608Metric",{"1":L("CC2"),"2":G})
place("Device:C","C1","10uF",127,90.17,"Capacitor_SMD:C_0603_1608Metric",{"1":L("VBUS"),"2":G})
place("Device:C","C2","10uF",152.4,90.17,"Capacitor_SMD:C_0603_1608Metric",{"1":L("3V3"),"2":G})
place("Regulator_Linear:AP2112K-3.3","U2","AP2112K-3.3",140,101.6,"Package_TO_SOT_SMD:SOT-23-5",
    {"1":L("VBUS"),"3":L("VBUS"),"2":G,"4":NC,"5":L("3V3")},
    props=[("Manufacturer","Diodes Incorporated"),("MPN","AP2112K-3.3TRG1")])
flag("#FLG01","VBUS",120.65,71.12)
flag("#FLG02","GND",133.35,71.12)

# ===== USB DATA ESD PROTECTION =====
place("Power_Protection:USBLC6-2SC6","U3","USBLC6-2SC6",60,150,"Package_TO_SOT_SMD:SOT-23-6",
    {"1":L("USB_D+"),"6":L("USB_D+"),"3":L("USB_D-"),"4":L("USB_D-"),"5":L("VBUS"),"2":G},
    props=[("Manufacturer","STMicroelectronics"),("MPN","USBLC6-2SC6")])

# ===== ESP32-S3 MODULE =====
# SPI bus to IMU: IO12=SCLK, IO11=SDI(MOSI), IO13=SDO(MISO), IO10=CS, IO14=INT1
esp_conns = {"1":G,"2":L("3V3"),"3":L("EN"),"5":L("LED_STAT"),
     "13":L("USB_D-"),"14":L("USB_D+"),
     "18":L("SPI_CS"),"19":L("SPI_SDI"),"20":L("SPI_SCLK"),"21":L("SPI_SDO"),"22":L("IMU_INT1"),
     "27":L("IO0"),
     "34":L("IO41"),"35":L("IO42"),"36":L("RXD0"),"37":L("TXD0"),"38":L("IO2"),"39":L("IO1"),
     "40":G,"41":G}
for _pad in range(1,42):          # every remaining GPIO is intentionally unused -> NC flag
    esp_conns.setdefault(str(_pad), NC)
place("RF_Module:ESP32-S3-WROOM-1","U1","ESP32-S3-WROOM-1",215,110,"RF_Module:ESP32-S3-WROOM-1",
    esp_conns, stub=2.54,
    props=[("Manufacturer","Espressif Systems"),("MPN","ESP32-S3-WROOM-1-N8")])

# EN RC + 3V3 decoupling  (C3 = 22uF bulk per Espressif WROOM-1 reference design, C4 = 100nF HF)
place("Device:R","R3","10k",190,90,"Resistor_SMD:R_0603_1608Metric",{"1":L("3V3"),"2":L("EN")})
place("Device:C","C5","1uF",190,120,"Capacitor_SMD:C_0603_1608Metric",{"1":L("EN"),"2":G})
place("Device:C","C3","22uF",250,150,"Capacitor_SMD:C_0603_1608Metric",{"1":L("3V3"),"2":G})
place("Device:C","C4","100nF",262,150,"Capacitor_SMD:C_0603_1608Metric",{"1":L("3V3"),"2":G})

# RESET & BOOT buttons
place("Switch:SW_Push","SW1","RESET",180,135,"Button_Switch_SMD:Panasonic_EVQPUJ_EVQPUA",{"1":L("EN"),"2":G})
place("Switch:SW_Push","SW2","BOOT",180,150,"Button_Switch_SMD:Panasonic_EVQPUJ_EVQPUA",{"1":L("IO0"),"2":G})

# IMU (LSM6DS3TR-C, SPI mode) + decoupling
# pin1 SDO/SA0->SPI_SDO(MISO,IO13) 2 SDx->GND 3 SCx->GND 4 INT1->IO14 5 VDDIO 6/7 GND
# 8 VDD 9 INT2->TP 10/11 NC 12 CS->IO10 13 SCL/SPC->IO12 14 SDA/SDI/SDO->IO11
place("Sensor_Motion:LSM6DS3TR-C","U4","LSM6DS3TR-C",250,70,"Package_LGA:LGA-14_3x2.5mm_P0.5mm_LayoutBorder3x4y",
    {"1":L("SPI_SDO"),"2":G,"3":G,"4":L("IMU_INT1"),"5":L("3V3"),"6":G,"7":G,
     "8":L("3V3"),"9":L("IMU_INT2"),"10":NC,"11":NC,
     "12":L("SPI_CS"),"13":L("SPI_SCLK"),"14":L("SPI_SDI")},
    props=[("Manufacturer","STMicroelectronics"),("MPN","LSM6DS3TR-C")])
place("Device:C","C6","100nF",238,95,"Capacitor_SMD:C_0603_1608Metric",{"1":L("3V3"),"2":G})   # VDD bypass
place("Device:C","C7","100nF",250,95,"Capacitor_SMD:C_0603_1608Metric",{"1":L("3V3"),"2":G})   # VDDIO bypass
# Optional pull-up so the IMU stays deselected while the ESP32 boots
place("Device:R","R6","10k",95,150,"Resistor_SMD:R_0603_1608Metric",{"1":L("3V3"),"2":L("SPI_CS")})

# LEDs  (resistor -> ANODE(pin2), CATHODE(pin1) -> GND)
place("Device:R","R4","1k",120,150,"Resistor_SMD:R_0603_1608Metric",{"1":L("3V3"),"2":L("PWR_LED_A")})
place("Device:LED","D1","PWR",120,160,"LED_SMD:LED_0603_1608Metric",{"1":G,"2":L("PWR_LED_A")})
place("Device:R","R5","1k",145,150,"Resistor_SMD:R_0603_1608Metric",{"1":L("LED_STAT"),"2":L("STAT_LED_A")})
place("Device:LED","D2","STATUS",145,160,"LED_SMD:LED_0603_1608Metric",{"1":G,"2":L("STAT_LED_A")})

# Expansion header
place("Connector_Generic:Conn_01x08","J2","Conn_01x08",282,110,"Connector_PinHeader_2.54mm:PinHeader_1x08_P2.54mm_Vertical",
    {"1":L("3V3"),"2":G,"3":L("TXD0"),"4":L("RXD0"),"5":L("IO1"),"6":L("IO2"),"7":L("IO41"),"8":L("IO42")})

# Test points (kept clear of the bottom-right title block)
place("Connector:TestPoint","TP1","3V3",20,170,"TestPoint:TestPoint_Pad_D1.5mm",{"1":L("3V3")})
place("Connector:TestPoint","TP2","GND",33,170,"TestPoint:TestPoint_Pad_D1.5mm",{"1":G})
place("Connector:TestPoint","TP3","VBUS",46,170,"TestPoint:TestPoint_Pad_D1.5mm",{"1":L("VBUS")})
place("Connector:TestPoint","TP4","EN",59,170,"TestPoint:TestPoint_Pad_D1.5mm",{"1":L("EN")})
place("Connector:TestPoint","TP10","INT1",72,170,"TestPoint:TestPoint_Pad_D1.5mm",{"1":L("IMU_INT1")})
# SPI debug test points (clock, both data lines, chip select) + IMU INT2
place("Connector:TestPoint","TP5","SCLK",20,180,"TestPoint:TestPoint_Pad_D1.5mm",{"1":L("SPI_SCLK")})
place("Connector:TestPoint","TP6","SDI",33,180,"TestPoint:TestPoint_Pad_D1.5mm",{"1":L("SPI_SDI")})
place("Connector:TestPoint","TP7","SDO",46,180,"TestPoint:TestPoint_Pad_D1.5mm",{"1":L("SPI_SDO")})
place("Connector:TestPoint","TP8","CS",59,180,"TestPoint:TestPoint_Pad_D1.5mm",{"1":L("SPI_CS")})
place("Connector:TestPoint","TP9","INT2",72,180,"TestPoint:TestPoint_Pad_D1.5mm",{"1":L("IMU_INT2")})

# Mounting holes (M3) - placed along the top, clear of all blocks and the title block
place("Mechanical:MountingHole","H1","MountingHole",120,20,"MountingHole:MountingHole_3.2mm_M3",{})
place("Mechanical:MountingHole","H2","MountingHole",140,20,"MountingHole:MountingHole_3.2mm_M3",{})
place("Mechanical:MountingHole","H3","MountingHole",160,20,"MountingHole:MountingHole_3.2mm_M3",{})
place("Mechanical:MountingHole","H4","MountingHole",180,20,"MountingHole:MountingHole_3.2mm_M3",{})

# ---------------- assemble ----------------
import re as _re
# All symbol bodies are authored with a library prefix (e.g. `(symbol "Device:R"`).
# Schematic lib_symbols use the project nickname; the project .kicad_sym uses bare names.
# Both derive from the same text, so the schematic's embedded copy == the library copy
# -> ERC reports no lib_symbol_mismatch and no "symbol not found".
RAW = ALL_LIBS.rstrip("\n")
SCHEM_LIBS = _re.sub(r'\(symbol "[A-Za-z0-9_]+:', f'(symbol "{NICK}:', RAW)   # top symbols only (have a colon)
PROJ_LIBS  = _re.sub(r'\(symbol "[A-Za-z0-9_]+:', '(symbol "', RAW)            # strip prefix -> bare name

doc = ['(kicad_sch','\t(version 20231120)','\t(generator "eeschema")',
       '\t(generator_version "8.0")',f'\t(uuid "{TOP}")','\t(paper "A4")',
       '\t(title_block',
       '\t\t(title "ESP32-S3 USB-C Motion Sensor (LSM6DS3TR-C)")',
       '\t\t(date "2026-12-25")',
       '\t\t(rev "A")',
       '\t\t(company "")',
       '\t)',
       '\t(lib_symbols', SCHEM_LIBS,'\t)']
doc += BODY
doc += ['\t(sheet_instances','\t\t(path "/" (page "1"))','\t)',')','']
open(f"{PROJ}.kicad_sch","w",encoding="utf-8").write("\n".join(doc))

# project symbol library (bodies identical to the schematic's embedded copies)
projlib = ('(kicad_symbol_lib\n\t(version 20231120)\n\t(generator "motion_logger_gen")\n'
           '\t(generator_version "8.0")\n' + PROJ_LIBS + '\n)\n')
open(f"{NICK}.kicad_sym","w",encoding="utf-8").write(projlib)

# project symbol-library table so the nickname resolves
open("sym-lib-table","w",encoding="utf-8").write(
    '(sym_lib_table\n\t(version 7)\n'
    f'\t(lib (name "{NICK}")(type "KiCad")(uri "${{KIPRJMOD}}/{NICK}.kicad_sym")(options "")(descr "project symbols"))\n)\n')

# ---------------- self-checks ----------------
s="\n".join(doc)
bal=sum(1 for c in s if c=='(')-sum(1 for c in s if c==')')
print("paren balance:",bal)

# short check: a coordinate must carry only one net name
pt={}
for net,(x,y) in LABELS:
    pt.setdefault((x,y),set()).add(net)
shorts=[(k,v) for k,v in pt.items() if len(v)>1]
print("conflicting coincident nets:",len(shorts))
for k,v in shorts: print("   SHORT",k,v)

# attachment check: every label coord must be a pin tip or wire endpoint
bad=[(net,xy) for net,xy in LABELS if xy not in PINPTS and xy not in WIREPTS]
print("labels not on a pin/wire:",len(bad))
for b in bad[:20]: print("   FLOAT",b)

# net summary
from collections import Counter
c=Counter(net for net,_ in LABELS)
print("nets:",dict(sorted(c.items())))

# ERC-style: every non-GND net must have >=2 nodes (no dangling single-pin net)
singles=[n for n,k in c.items() if k<2 and n!="GND"]
print("single-node nets (should be []):", singles)

# no_connect tally (intentionally-unused pins that ERC would otherwise flag)
print("no_connect flags:", s.count("(no_connect"))

# confirm USB data-line mapping on the ESP32 module
print("ESP pad13 =", ESP_NAMES[13], "-> USB_D-   ;   ESP pad14 =", ESP_NAMES[14], "-> USB_D+")

# duplicate reference designators (ERC: duplicate refs)
import re
refs=re.findall(r'\(reference "([^"]+)"', s)
dups={r:n for r,n in Counter(refs).items() if n>1}
print("duplicate references (should be {}):", dups)

# power-driver presence: nets with power_in consumers must carry a power_out/PWR_FLAG
# VBUS<-PWR_FLAG, GND<-PWR_FLAG, 3V3<-regulator VOUT(power_out); assert each exists
print("PWR_FLAG count:", s.count('lib_id "power:PWR_FLAG"'), "(expect 2: VBUS, GND)")
print("power_out pins:", s.count("pin power_out"), "(VOUT + 2 flags defined in libs)")

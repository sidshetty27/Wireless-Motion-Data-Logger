# Wireless Motion Data Logger

A custom ESP32-S3 circuit board with a 6-axis motion sensor, programmed in MicroPython. The board samples acceleration and rotation, logs the data to flash, and streams it over Wi-Fi to a laptop for live plotting.

Status: in design (Revision A).

## Repository layout

| Folder | Contents |
|---|---|
| `hardware/` | KiCad project, schematic PDF, manufacturing files |
| `firmware/` | MicroPython code that runs on the board |
| `host/` | Laptop-side Python scripts for receiving and plotting data |
| `docs/` | Project plan, datasheets, photos and measurements |

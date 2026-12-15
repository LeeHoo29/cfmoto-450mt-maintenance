# CFMOTO 450MT Genuine OEM Parts, Troubleshooting, TSBs & Official Links

Sources: CFMOTO 450MT (`CF400-8`) Parts Catalog, Official Owner's Manual (`6AQV-380101-6000-11`), and NHTSA / CFMOTO Service Notices (`SVC-2025-01`, `SVC-2025-11`).

## 1. Verified Genuine OEM Part Numbers & Cross-References

### Routine Service Consumables

| Part Name | Genuine CFMOTO Part Number | Cross-Reference / Specification |
| --- | --- | --- |
| Engine Oil Filter (Spin-on) | `0700-070200-00001` (supersedes `0700-070200`) | Shared across CFMOTO 450MT, 450SR/SS, 450NK, 450CL-C; uses 902 cup wrench |
| Oil Drain Bolt Sealing Washer | `0010-021014` | `M12` crush washer (replace every oil change) |
| Standard Air Filter Element | `0SQV-112000-1000` | Pleated paper element (`F41-05`) |
| Airbox Lid Seal Ring | `0SQV-110000-5000-21` | Rubber perimeter seal (`F41-04`) |
| OEM Dual-Stage Foam Air Filter | `0SQV-112000-8911` | Official CFMOTO off-road washable foam upgrade |
| OEM Airbox Prefilter | `0SQV-112000-8912PC` | Official CFMOTO dust pre-filter |
| Spark Plug (x2) | `0SQV-170200-1000` | **Torch BN8RTI** (Gap 0.8 ~ 1.0 mm) |
| Ignition Coil (x2) | `0SQV-178000-1000` | Stick coil (`E02-1-10`) |
| Front Brake Pad Set | `6GUV-0811A0-6000` | Aftermarket cross-ref: **Brembo 07BB19** (J.Juan 4-piston radial caliper) |
| Rear Brake Pad Set | `A000-0801D0` | Aftermarket cross-ref: **Brembo 07BB02** (J.Juan single-piston caliper) |
| Exhaust Port Gasket (x2) | `6090-020010` | Header-to-head crush gasket (`F02-01`) |

### Drivetrain, Wheels, Controls & Common Crash/Wear Parts

| Part Name | Genuine CFMOTO Part Number | Specification / Notes |
| --- | --- | --- |
| Drive Chain | `3120913` | **520 pitch, 116 links** O/X-ring chain |
| Rear Sprocket (47T) | `6AQV-110005-6000` | 47-tooth (`F11-18`); stock gearing is **14T front / 47T rear** |
| Rear Sprocket Cush Damper (x6) | `6L30-110003` | Rubber hub cush drive dampers (`F11-10`) |
| Rear Sprocket Lock Nut (x6) | `30204-080810` | `M8` self-locking nut (`F11-12`) |
| Rear Axle Nut | `6AQV-060006-1000-M1` | `M16 x 1.5` (`F11-01`), torque 105 ~ 110 N.m |
| Rear Wheel Bearing (x2) | `30400-01784` | Wheel hub bearing (`F11-06`); sprocket carrier bearing: `6AQV-110300-1000-20` |
| Rear Wheel / Carrier Oil Seals | `6AQV-110104-6000-20` / `6AQV-110300-1000-21` | Hub seal (`F11-05`) / Sprocket carrier seal (`F11-15`) |
| Chain Guide (Lower Rear) | `6AQV-804900-6000` | Official heavy-duty rear sprocket chain guide |
| Front Brake Disc (320 mm) | `6AQV-080001-1000-M1` | Uses `6KJ0-080005` disc bolts |
| Wheel Speed Sensor (ABS) | `6L30-080020` | Front/rear ABS sensor (`F08-04`) |
| Clutch Cable | `6AQV-100600-6000` | Mechanical pull cable (`F10-21`) |
| Clutch Lever Blade | `6WWV-100201-5000` | Full clutch perch assy: `6WWV-100200-5003` |
| Throttle Cables (Dual) | `6AQV-100400-6001` / `6AQV-100500-6001` | Main cable (`F10-08`) / Adjustable cable (`F10-09`) |
| Handlebar Pipe | `6AQV-100100-6001` | Stock tapered handlebar (`F10-13`) |
| LH / RH Handlebar Switch Assy | `6AQV-166000-7101` / `6AQV-167000-7100` | Left menu/turn switch (`F10-25`) / Right start-kill switch (`F10-23`); ABS button: `6AQV-169470-6000` |
| Rear Brake Pedal Assy | `6AQV-080300-6000` | Right foot brake lever (`F08-32`) |
| High Front Fender | `6AQV-050701-6100-0EN00` (Blue) / `-0HJ00` (Grey/Black) | High fender conversion/replacement (`F04-3-B-02`) |
| Water Pump Sub-Assembly | `0SQV-081000-1000-10-0BU00` | Mist Silver Black (`E08-03`) |

## 2. Factory Troubleshooting & Diagnostic Guide

### Safety Interlocks (Check First on No-Crank!)

- **Side Stand Down + In Gear** = Engine will **NOT crank** (and shuts off immediately if shifted into gear with side stand down).
- **In Gear + Side Stand Up** = Engine cranks **ONLY when clutch lever is pulled in** (clutch switch must close).
- **Neutral + Ignition ON + Kill Switch ON** = Normal start (wait for TFT boot animation/self-test to finish before pressing starter; never crank > 5 seconds continuously - wait 15 seconds between attempts).

### Symptom-to-Cause Matrix (Owner's Manual pp. 152-153 & Service Manual)

| Symptom | Subsystem | Factory Checkpoints & Remedies |
| --- | --- | --- |
| **Engine Cranks, Won't Start** | Fuel System | Empty tank (add >= 95# unleaded); clogged/failed fuel pump (listen for pump prime at key-on); stale/water-contaminated fuel; **pinched EVAP/carbon canister vent hose** creating tank vacuum. |
| **Engine Cranks, Won't Start** | Ignition / Electrical | Fouled or worn spark plugs (`BN8RTI`, gap 0.8 ~ 1.0 mm); loose spark plug cap or failed stick coil (`0SQV-178000-1000`); blown EFI/ignition fuse under seat; loose ECU/pickup coil/stator connector; low battery voltage (< 12.8 V rest). |
| **Engine Cranks, Won't Start** | Compression / Mechanical | Intake manifold boot air leak; tight/zero valve clearance holding valves open; jumped timing chain; worn piston rings/cylinder. |
| **Loss of Power / Sluggish Acceleration** | Intake, Fuel & Ignition | Clogged air filter (`0SQV-112000-1000` - very common after dusty trails); incorrect spark plug gap; intake boot air leak; poor fuel quality; dirty throttle body. |
| **Loss of Power / Sluggish Acceleration** | Clutch & Drivetrain | **Slipping clutch** (zero free play at clutch lever - restore 10 ~ 20 mm at ball tip / 2 mm at perch; wrong car oil with friction modifiers instead of JASO MA2; worn friction plates); **dragging brake caliper**; **over-tightened drive chain** (< 30 mm slack). |
| **Coolant Temp Warning (> 115 C / Red Bar)** | Cooling System | Stop safely and idle/cool down (do NOT open hot cap). Check mud-packed radiator fins, low coolant in reservoir, blown radiator fan fuse or seized fan motor, kinked coolant hose, or water pump seal leak (`0SQV-081000-1000-10-0BU00` weep hole). |
| **EFI Fault Lamp Stays Lit While Running** | Bosch Engine Management | Read fault detail directly on TFT (`ENT` -> `Vehicle Settings` -> `Vehicle Info` -> `Fault Content`), or read OBD/PDA diagnostic connector under seat. Common triggers: O2 sensor connector (2 headers), battery undervoltage, unplugged sensor during tank removal. |
| **ABS Lamp Stays Lit After Rolling Off** | Bosch ABS | Normal: lit at key-on, extinguishes once wheels roll > ~5-10 km/h. Fault: stays lit while riding -> check front/rear wheel speed sensor (`6L30-080020`) air gap, mud/metal debris on tone ring (`6AQV-080002-1000`), bent tone ring after off-road hit, or sensor wire damage. Conventional hydraulic brakes remain active. |
| **Fuel Tank Whoosh / Deformed / Fuel Starvation** | EVAP Carbon Canister | Tank breather / adsorption hose pinched under rear of fuel tank or tip-over rollover valve installed upside down. Clear obstruction immediately before fuel pump burns out. |

## 3. Official Technical Service Bulletins (TSBs)

- **`SVC-2025-01` (Issued Feb 12, 2025 - PDI & Assembly Specifications)**: Clarifies factory free-play targets for Ibex 450 / 450MT: clutch perch gap **2 mm**, front brake lever free play **5 ~ 10 mm**, rear brake pedal free play **10 ~ 20 mm**, throttle cable free play **2 ~ 5 mm**, chain slack **30 ~ 40 mm**, cold tire pressure **32 psi front / 32 psi rear** (solo standard).
- **`SVC-2025-11` / `WAR-2025-07` (Issued Oct 27, 2025 - Dashboard Odometer Reset Fix)**: Affects MY2025 Ibex 450 / 450MT (all VINs) and early MY2026 units (VIN ending <= 4954). An OTA / dealer dashboard firmware update resolves a bug where the total ODO odometer could randomly reset and count from zero again. Check firmware under `System Settings` -> `System Upgrade` (Wi-Fi OTA) or `About`.

## 4. Official Manuals & OEM Exploded Parts Portals

- **Official CFMOTO Chinese Owner's Manual PDF (`CF400-8` / `CF400-8A`, 158 pages)**: `https://cfmoto.oss-cn-hangzhou.aliyuncs.com/tmp/upload/image/20240124/450MT_20231219.pdf`
- **Official European English Owner's Manual PDF (`CF400-8` / `CF400-8F`)**: `https://cfmoto.se/wp-content/uploads/2025/01/450MT-CF400-8-8F6AQV-380101-6201-12-EU23C-OM-20240313.pdf`
- **Official US Ibex 450 Owner's Manual PDF (CFMOTO USA)**: `https://www.cfmotousa.com/assets/cfmoto/images/owners_manuals/2025-cfmoto-ibex450-om-usa-20240408.pdf`
- **Official Service Notice `SVC-2025-01` PDF (Free-Play Specs)**: `https://static.oemdtc.com/NHTSA-PDFs/MC-11029989-0001.pdf`
- **Official Service Notice `SVC-2025-11` PDF (Dashboard ODO Update)**: `https://static.oemdtc.com/NHTSA-PDFs/MC-11030163-0001.pdf`
- **Online OEM Exploded Microfiche Diagrams (`2024-2026 450MT CF400-8`)**:
  - Partzilla OEM Diagrams: `https://partzilla.com/catalog/cfmoto/motorcycle/2024/450mt-cf400-8`
  - AU/NZ Dealer Microfiche (`E01-E08` Engine & `F01-F41` Chassis): `https://www.ktmonlineparts.com.au/partFinder/fiche/cf-moto/2024/450mt-cf400-8`

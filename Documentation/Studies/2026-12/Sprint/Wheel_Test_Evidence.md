# KRYO Sprint wheel: fit, bench observations and simulation

## Physical observations

| Observation | Result | Limit |
| --- | --- | --- |
| Printed bore measurement on the earlier B trial | Team reported about 7.6 mm from nominal 8.20 mm CAD. The next coupon was changed to 8.60 mm CAD (7.10 mm flat-to-back, 5 mm coupon depth). | The new printed bore, actual usable motor flat and full-depth engagement were not verified. The coupon omits the fastener pocket. |
| Visible wobble | A team video showed apparent side-to-side runout. | No dial-indicator result. Shaft straightness, seating, screw pressure, tyre fit and printed geometry are unconfirmed causes. |
| Restrained-wheel motor test | The team reported a highest observed current of **approximately 10–11 A**. The wheel/tyre held during the reported test. | The measurement point (individual motor or supply), peak duration, current limiting and torque are not documented. Treat this as an observed peak, not a continuous current, rated stall current, torque rating, or wheel strength validation. |
| Print status | One physical hub/rim was printed; handedness is not confirmed. The remaining three were not started when last reported. | Identify the physical part before preparing another handed plate. No completed four-wheel set is claimed. |

## Static CalculiX case set A: S1 ABS hub

[Input deck](../../../../CAD/Studies/2026-12/Sprint/S1/ABS-Hub-FEA/S1_ABS_Hub_CalculiX.inp) · [Tabulated solver results](S1_ABS_Hub_FEA_Results.csv). This older model isolates the 32 mm hub, fixes the web band and applies prescribed bearing pressure. It assumes isotropic dense ABS, E = 1.9 GPa, Poisson ratio 0.35. It does not calculate screw preload, fatigue, impact, print-layer strength or retention.

| Case | Radial load | Drive torque | Model engagement | Peak von Mises | Max displacement |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 36.8 N | 0.725 N·m | 17 mm | 12.28 MPa | 0.028 mm |
| 2 | 110.4 N | 0.725 N·m | 17 mm | 12.27 MPa | 0.030 mm |
| 3 | 110.4 N | 2.00 N·m | 17 mm | 33.88 MPa | 0.078 mm |
| 4 | 36.8 N | 0.725 N·m | 14 mm | 15.28 MPa | 0.035 mm |

## Static CalculiX case set B: later 8.60 mm PLA+ wheel study

These are archived analytical results transcribed from the later 8.60 mm study. The exact later CAD, solver inputs and raw output are not in this snapshot. The full wheel screened two angular positions under 110.36 N radial, 4.34 N·m drive and 20 N side load with a homogeneous 1.9 GPa PLA+ approximation. Peak von Mises stress was **6.96 and 6.40 MPa** and peak displacement **0.170 and 0.166 mm** respectively. Geometry simplified tyre retention. This is not a wheel load rating.

A **separate** shaft-interface submodel projected local tensile stress of **7.51 vs 15.15 MPa** at 0.725 N·m and **44.97 vs 90.69 MPa** at the 4.34 N·m screening value, for 20 vs 10 mm engagement. These are local tensile estimates, not comparable directly to full-wheel von Mises. The 30 MPa comparison value was assumed, not a measured printed allowable. There is no evidence that 20 mm engagement physically fits the motor, bracket and wheel.

## Before track use

With power off, measure bore and shaft flat-to-back, actual engagement with the bracket and spacer, set-screw contact, axial retention and lateral/radial runout. Then perform a supervised, current-limited rolling test and check fastener movement, temperature, tyre displacement and repeatability before controlled hurdle trials. If the printed design cannot meet fit or duty requirements, compare a machined aluminium hub with replaceable rubber tread.

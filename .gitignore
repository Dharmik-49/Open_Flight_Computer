⚠️ EDUCATIONAL HOBBY PROJECT. UNTESTED DESIGN UNTIL A TAG SAYS OTHERWISE. This project controls recovery deployment devices and includes an experimental guidance mode. Never connect a live igniter during bench work. Follow your rocketry club's safety code and local law (India: Explosives Act, DGCA airspace rules, IN-SPACe/club guidelines). Guided flight may be restricted. No warranty.

# Active-Fin-Controlled Model Rocket

A complete hardware/CAD/firmware/simulation project for a model rocket with:

- Servo-actuated fins for roll stabilization and pitch/yaw damping.
- Optional waypoint-guidance mode during coast phase (configurable airborne target in geodetic or local NED coordinates).
- FC-controlled dual deployment: PYRO1 = apogee (drogue), PYRO2 = main (altitude-based).
- 100% through-hole components.
- Verified in simulation before hardware assembly.

## Scope & Limitations
1. Fin control provides modest lateral correction; expect limited accuracy based on sim results.
2. Altitude error is unavoidable; target validation rejects unrealistic airborne targets.
3. NEO-6M GPS accuracy (~2.5 m CEP) impacts guidance.
4. Regulatory compliance is the user's responsibility; check club rules/IN-SPACe/DGCA.

## Build Order
0. Tooling & Scaffold (Complete)
1. System Design (Next: Power Budget, SAB, BOM)
2. Mechanical CAD
3. KiCad PCB Design
4. Integrated Assembly CAD
5. Firmware Development
6. Simulation & Testing
7. Integration, Docs, Release

## Repo Structure
```
/hardware  : Schematics, PCBs
/cad       : Parametric mechanical CAD
/firmware  : ESP32 control firmware
/simulation: SITL, SPICE, 3D visualizer
/docs      : Design reports, safety docs
.github/   : CI workflows
```

## Licenses
- Hardware/CAD: CERN-OHL-P-2.0 ([LICENSE-HARDWARE](LICENSE-HARDWARE))
- Firmware/Software: MIT ([LICENSE-SOFTWARE](LICENSE-SOFTWARE))
- Documentation: CC-BY-4.0 ([LICENSE-DOCS](LICENSE-DOCS))

## Contributing
Report issues to GitHub. PRs welcome on the `phase/x-name` branch. Follow the PR template and design phase reviews.
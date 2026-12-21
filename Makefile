# Makefile for Active-Fin Model Rocket Project

# Tooling Definitions
KICAD_CLI := /c/Program\ Files/KiCad/10.0/bin/kicad-cli.exe
PLATFORMIO_CMD := pio
BLENDER := /c/Program\ Files/Blender\ Foundation/Blender\ 5.3/blender.exe
CQ_SCRIPT := python
SPICE := /c/Program\ Files/ngspice-35/ngspice.exe

# Default target
all: setup cad pcb blender

# Phase 0: Setup & Scaffolding (Already Done)
setup:
	@echo "Phase 0: Already complete (ENV setup, docs, Makefile, CI)"

# Phase 1: System Design (Current)
# Design reports, BOM, power budget, pinmap

# Phase 2: Mechanical CAD
cad:
	(cd cad && python param_script.py airframe)
	(cd cad && python param_script.py fins)
	(cd cad && python param_script.py fcm)
	cq_docker -o cad/assembly.py
	mkdir -p output/cad
	cp cad/*.step output/cad/

# Phase 3: KiCad PCB Design
pcb:
	$(KICAD_CLI) --no-render pcb export bom --output output/hardware/bom_interactive.xml --component-filter="Not DNP"
	$(KICAD_CLI) --no-render pro export gerber --output output/hardware/gerber/
	pio -f hardware/kicad/fc_board/project.kicad init

# Phase 4: Integrated CAD
blender:
	$(BLENDER) --background -P cad/import_pcb.py -- output/hardware/gerber/
	$(BLENDER) --background -P cad/assembly.py
	$(BLENDER) --background -P cad/replay_flight.py

# Phase 5: Firmware
fw:
	pio run -e esp32dev -d firmware/
	pio test -d firmware/

# Phase 6: Simulation
sim:
	pytest simulation/
	python simulation/viz/server.py
	$(SPICE) simulation/spice/power.cir

# Utility Targets
prepare:
	# Install Python deps (execute manually)
	python -m pip install -r requirements.txt
	# Setup CAD tools (ensure paths)

check_kicad:
	if not exist $(KICAD_CLI) (echo "KiCad CLI not found"; exit 1)

clean:
	rm -rf output/*
	# Add more clean commands later

# (Add more phase targets as phases progress)

PYTHON ?= python3
export PYTHONPATH := src
export MPLCONFIGDIR ?= /tmp/qcotrust-mpl

.PHONY: test smoke reproduce robot-pilot clip-art figures paper-assets highlight verify release-contract

test:
	$(PYTHON) -m unittest discover -s tests -v

smoke: test
	$(PYTHON) -m qcotrust.cli all --config configs/smoke_v2.json --output /tmp/qcotrust-smoke-v2-results --figures /tmp/qcotrust-smoke-v7-figures

reproduce:
	$(PYTHON) -m qcotrust.cli all --config configs/paper_v2.json

robot-pilot:
	$(PYTHON) scripts/run_robot_pilot_v1.py
	$(PYTHON) scripts/make_robot_pilot_assets_v1.py

clip-art:
	$(PYTHON) scripts/make_clip_art_v7.py

figures: clip-art
	$(PYTHON) -m qcotrust.cli figures --results results/reference_v2 --output figures_v7
	$(PYTHON) scripts/make_concept_figures_v7.py

paper-assets:
	$(PYTHON) scripts/make_paper_assets_v7.py --results results/reference_v2/seed_metrics.csv --paper paper_v7

highlight:
	npm ci --prefix media/highlight
	blender -b --factory-startup -t 8 --python-exit-code 1 -P media/highlight/studio.py -- --out build/highlight/studio
	node media/highlight/render.mjs

verify:
	$(PYTHON) -m qcotrust.cli verify --root .

release-contract: test verify
	$(PYTHON) -m qcotrust.cli figures --results results/reference_v2 --output /tmp/qcotrust-release-v7-figures
	$(PYTHON) scripts/make_robot_pilot_assets_v1.py --output /tmp/qcotrust-release-v75-robot-figure --artifacts /tmp/qcotrust-release-v75-robot-artifacts
	$(PYTHON) scripts/make_release_manifest_v7.py

<h1 align="center">波動<br>Hado</h1>

<p align="center"><i>hadō: Japanese for "wave", or "wave motion"</i><br>
A control panel you can use in thick gloves. Formerly <b>RAFUI</b>.</p>

Hado is a sealed, glass-free control panel for places where touchscreens fail: cold stores, wet food plants and
outdoor terminals, where workers wear thick insulated gloves. A small transmitter in the glove sends a radio signal.
Sensors under the panel cover measure the **phase and amplitude difference** of that signal and work out where the
finger is, so the panel works through the glove, through frost and through water.

This repository holds the first proof of concept, built in March and April 2026 under the name
**RAFUI (Radio Frequency User Interface)**: a ring transmitter, a bracelet receiver with an AD8302 chip, an ESP32-S3
that streams the readings over Bluetooth, and a PC app that learns to tell touch points apart.

- **Website:** [hado-eta.vercel.app](https://hado-eta.vercel.app) (source: [ProgramHamza/hado_website](https://github.com/ProgramHamza/hado_website))
- **Status:** lab proof of concept. After about 5 minutes of calibration it tells apart 3 virtual buttons.
- **Builds on:** SkinTrack, Carnegie Mellon University, CHI 2016 ([paper](https://yangzhang.dev/research/SkinTrack/SkinTrack.pdf)).

<p align="center">
  <img src="docs/images/prototype_bracelet_1.jpg" width="32%" alt="RAFUI bracelet prototype on the wrist" />
  <img src="docs/images/prototype_bracelet_2.jpg" width="32%" alt="RAFUI receiver board on the bracelet" />
  <img src="docs/images/proof_of_concept.jpg" width="24%" alt="Proof of concept on the hand" />
</p>

## How it works

1. **Transmitter.** A standard CMOS oscillator on a ring emits an 80 MHz signal into the skin.
2. **Receiver.** A bracelet with an AD8302 gain and phase detector compares the signal at two points. The chip outputs
   two voltages: `vmag` (amplitude difference) and `vph` (phase difference).
3. **Streaming.** An ESP32-S3 reads both voltages with its ADC at 50 Hz and sends them over Bluetooth Low Energy
   ([`firmware/`](firmware/)).
4. **Recognition.** The PC app ([`pc_app/`](pc_app/)) records an idle baseline, then a training session where the user
   presses each button. It cuts the stream into windows of 100 samples (2 s), computes 10 features per window (mean,
   standard deviation, slope, largest jump and zero-crossing rate of `vmag` and `vph`) and clusters them:
   - **Model 1:** k-medoids with 4 clusters (idle + 3 buttons). A window too far from every medoid is marked as noise.
   - **Model 2:** each period (idle, button 1, 2, 3) is recorded separately, and each class gets its own medoid.
5. **Output.** The live view shows the signal, the cluster plot and the recognised button.

The touch position is not computed geometrically yet. The system learns what each button "looks like" in the signal
during calibration, which is why it needs about 5 minutes of calibration and handles 3 buttons.

<p align="center">
  <img src="data/cluster_graphs/cluster_graph_20260316T211457Z.png" width="48%" alt="Training clusters, 16 March 2026" />
  <img src="data/cluster_graphs/cluster_graph_20260428T164021Z.png" width="48%" alt="Training clusters, 28 April 2026" />
</p>

*Training sessions as clusters of mean `vmag` against mean `vph`; stars are the medoids. Left: 16 March 2026.
Right: 28 April 2026.*

## History: from RAFUI to Hado

- **March 2026: RAFUI.** The project started as **RAFUI, Radio Frequency User Interface**: a ring and a bracelet
  that turned the skin into a touchpad. The first prototype, the 35 recorded sessions and the case in this
  repository are from this stage, which is why the code files are still called `rafui_*`.
- **March to April 2026:** training sessions, two recognition models and a first custom AD8302 board in KiCad.
- **Later in 2026:** after advice from mentors, the idea moved from wearables to industrial work gloves.
  The ring became an insert sewn into the glove, and the bracelet's sensors moved into a sealed panel.
- **November 2026: renamed Hado.** 波動 (hadō) is Japanese for wave, or wave motion: every press travels as a radio
  wave, and the name is short and easy to say in any language. This repository was renamed from `rafui` to `hado`
  at the same time, and the website moved to its own repository.

What changes between the prototype and the plan:

| | RAFUI (this prototype) | Hado (plan) |
|---|---|---|
| Transmitter | ring on the finger | insert sewn into the work glove |
| Receiver | bracelet on the wrist | sensors under a sealed panel cover |
| Signal | 80 MHz, uncoded | coded signal in a licence-free ISM band (13.56 or 40.68 MHz) |
| Who is pressing | not known | the code identifies the worker, so permissions follow the glove |
| Position | 3 calibrated buttons | calibration-free 2D tracking (goal) |

Next steps: a multi-channel receiver and calibration-free 2D tracking, then a go/no-go test with 10 people, 3 glove
types and a 4 mm cover (pass: mean error under 10 mm and touch detection above 97 %).

## Repository

```
hado/
├── firmware/         ESP32-S3 MicroPython: reads the AD8302 and streams over Bluetooth
├── pc_app/           operator GUI, Bluetooth client, idle calibration, recognition models 1 and 2
├── data/
│   ├── sessions/     35 recorded sessions (idle, training, periods), 14 March - 28 April 2026
│   └── cluster_graphs/  cluster plots saved after each training
├── early_sketches/   my first hand-written scripts, before the AI-assisted versions
├── hardware/
│   ├── case/         3D-printed case (STEP and 3MF)
│   └── pcb/          screenshots of the first custom AD8302 board in KiCad (work in progress)
└── docs/             pitch deck, one-pager and Hado overview (Slovak), photos
```

| Path | What it is |
|---|---|
| [`firmware/esp32_rafui_vibecode.py`](firmware/esp32_rafui_vibecode.py) | Copy to the ESP32-S3 as `main.py`. `vmag` on GPIO 4, `vph` on GPIO 5. Needs `aioble`. |
| [`pc_app/rafui_run_vibecode.py`](pc_app/rafui_run_vibecode.py) | The app to start: connect, calibrate idle, train model 1 or 2, run live recognition. |
| [`pc_app/rafui_basic_print_vibecode.py`](pc_app/rafui_basic_print_vibecode.py) | Bluetooth client with reconnects and a short handshake. |
| [`pc_app/rafui_idle_write_vibecode.py`](pc_app/rafui_idle_write_vibecode.py) | Records the idle baseline. |
| [`pc_app/rafui_recog_model_vibecode.py`](pc_app/rafui_recog_model_vibecode.py) | Model 1: features, k-medoids, noise rejection. |
| [`pc_app/rafui_recog_model_2_vibecode.py`](pc_app/rafui_recog_model_2_vibecode.py) | Model 2: one medoid per recorded period. |
| [`data/data_format_example.jsonc`](data/data_format_example.jsonc) | The session file format, with an example. |
| [`docs/rafui_deck_2026-03_sk.pdf`](docs/rafui_deck_2026-03_sk.pdf) | Pitch deck, March 2026 (Slovak). |
| [`docs/rafui_one_pager_2026-03_sk.pdf`](docs/rafui_one_pager_2026-03_sk.pdf) | One-pager, March 2026 (Slovak). |
| [`docs/hado_overview_2026-11_sk.pdf`](docs/hado_overview_2026-11_sk.pdf) | Project overview after the rename, November 2026 (Slovak). |

## Run it

```bash
pip install -r requirements.txt
python pc_app/rafui_run_vibecode.py
```

Without the hardware you can still open the recorded sessions in `data/sessions/`. New sessions, trained models and
cluster plots are saved under `data/` (models in `data/models/`, which is not committed).

Known limits: the Bluetooth handshake string is a fixed development value, not real security, and
`pc_app/model2_period_detect_demo.py` still points to the file paths on my laptop. The earliest `periods_*.json`
file uses an older format than the current model 2 loader.

## Hardware

- Transmitter: standard CMOS 80 MHz oscillator on a ring.
- Receiver: AD8302 gain and phase detector board on a bracelet, ESP32-S3.
- Case: [`hardware/case/`](hardware/case/), printed in PLA and TPU.
- Custom PCB: a first AD8302 board was started in KiCad in March and April 2026
  ([screenshots](hardware/pcb/screenshots/)); it has not been made yet.

<p align="center">
  <img src="hardware/pcb/screenshots/board_layout.png" width="40%" alt="AD8302 board layout in KiCad" />
  <img src="hardware/pcb/screenshots/board_3d.png" width="40%" alt="3D view of the AD8302 board" />
</p>

## Use of AI

The files ending in `_vibecode` (firmware and PC app) were written with AI coding tools from my design and
hardware tests. My first hand-written scripts are in [`early_sketches/`](early_sketches/). The hardware, the
measurements and the recorded data are my own.

## Author

Marek Hromada (founder of Hado, CTO). Team on the [website](https://hado-eta.vercel.app).

## License

No license: all rights reserved. You may read the code, but please ask before reusing it.

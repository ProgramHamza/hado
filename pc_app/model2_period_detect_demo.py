import json
from pathlib import Path
from rafui_recog_model_2_vibecode import train_from_period_file, predict as predict_v2, load_model as load_model_v2

# Paths to period files
period_files = [
    "c:/Users/mhrom/Downloads/rafui/json/idle_20260316T211331Z.json",
    "c:/Users/mhrom/Downloads/rafui/json/btn_1_20260316T211331Z.json",
    "c:/Users/mhrom/Downloads/rafui/json/btn_2_20260316T211331Z.json",
    "c:/Users/mhrom/Downloads/rafui/json/btn_3_20260316T211331Z.json",
]

# Combine all periods into one JSON file
all_periods = []
for p in period_files:
    samples = json.loads(Path(p).read_text(encoding="utf-8"))
    label = Path(p).stem.split('_')[0].upper()
    all_periods.append({"label": label, "samples": samples})

period_path = Path("c:/Users/mhrom/Downloads/rafui/json/periods_script.json")
period_path.write_text(json.dumps(all_periods, indent=2), encoding="utf-8")

# Train Model 2
model = train_from_period_file(str(period_path))

# For demonstration, predict on each period file
for period in all_periods:
    label = period["label"]
    samples = period["samples"]
    print(f"\n--- {label} ---")
    for sample in samples[:10]:  # Show first 10 predictions
        vmag = float(sample["vmag"])
        vph = float(sample["vph"])
        raw = [[vmag, vph]]
        pred_label, confidence = predict_v2(raw, model)
        print(f"Predicted: {pred_label}, Confidence: {confidence:.2f}")

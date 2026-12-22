# Event camera simulation and image reconstruction

How can we generate events from ordinary frames, and how much of the next frame can we recover from events? This project explores both questions with two separate sequences.

- **Generate events** from 25 grayscale Blender renders. All inputs for this experiment are included.
- **Reconstruct an image** from an initial frame and 26 ms of events from the external three-plane simulation. Compare the result with simply reusing the initial frame.

## Reproduce the Blender experiment

Use Python 3.12 from the repository root. The included renders let you run the experiment without Blender, a GPU or a physical camera. The Blender project is saved as [practice.blend](practice.blend).

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run.py
python verify.py
```

On Windows, create the environment with `py -3.12 -m venv .venv` and activate it with `.venv\Scripts\Activate.ps1` in PowerShell.

The runner executes steps 1–7 without opening plot windows. Each run replaces the generated files in `experiment_01/`. To inspect a step interactively, enter that folder and run its script, for example `python step5.py` after step 4.

| Steps | What to inspect | Output |
| --- | --- | --- |
| 1–3 | Inspect the first two frames and locate changes above threshold | `step3_result.png` |
| 4 | Generate and sort events over all 24 frame intervals | `events.txt` |
| 5 | Plot event locations, blue for increases and red for decreases | `step5_result.png` |
| 6 | Plot 30,000 sampled events in x, y and time | `step6_result.png` |
| 7 | Check bounds, polarity and timestamp order, then count events in 50 ms bins | `step7_result.png` |

### How generation works

The 240 × 180 frames span one second at 24 fps. At each pixel, step 4 tracks a reference log intensity. Each change of 0.15 from that reference emits one event and updates the reference by the same amount. A large change can produce several events. The script estimates crossing times by linear interpolation in log intensity between frames.

Each space-separated row contains `time_seconds x y polarity`. Coordinates start at the top left. Polarity 1 means brighter and 0 means darker. The third axis in step 6 represents time, not scene depth.

### Reference results

| Total events | Positive | Negative | Active pixels |
| ---: | ---: | ---: | ---: |
| 294,615 | 136,031 | 158,584 | 24,727 of 43,200 (57.24%) |

![Positive and negative event counts in 50 ms bins](docs/distribution.png)

The original stream is preserved in `docs/reference-events.txt.gz`. The verification script checks timestamp order and range, compares event counts for each pixel and polarity, and reports the largest timing difference after matching events within each group. A Python 3.12 rerun matched all counts and differed by up to 0.107 ms in timing. Exact file equality is not expected across environments.

Timing between frames is estimated. The model cannot recover changes that reverse entirely between samples. It does not simulate sensor noise or refractory periods. If you change the frame rate, resolution or sequence length, also update the plot limits and validation constants in steps 3, 5 and 7.

## Reconstruct the three-plane sequence

Download the **simulation_3planes** text and image archive from the [UZH Event-Camera Dataset and Simulator](https://rpg.ifi.uzh.ch/davis_data.html). Extract its contents alongside the lesson scripts. Check that `simulation_3planes/events.txt`, `images.txt`, `images/frame_00000000.png`, `images/frame_00000001.png` and `depthmaps/frame_00000000.exr` are under the same sequence directory. The separate shapes_translation sequence is optional and unused by these scripts.

With the environment activated, run from the repository root. Close each figure to continue if an interactive window opens.

```bash
python -m pip install OpenEXR==3.5.5
cd simulation_3planes
python lesson2.py
python lesson3.py
python lesson4.py
python lesson5.py
python lesson6.py
python lesson7.py
```

Lesson 2 checks the file layout. Lesson 3 counts 82,227 events between 0.001 s inclusive and 0.027 s exclusive. Lessons 4–5 add or subtract 0.15 per event in log intensity, convert back to linear intensity and compare against the second frame. Lesson 6 plots events over time. Lesson 7 reads the depth map's Z channel and finds 43,200 valid pixels with mean depth 1.578.

| Prediction for frame 1 | Mean absolute error on a 0–1 scale |
| --- | ---: |
| Reuse frame 0 | 0.050019 |
| Update frame 0 using events | 0.011951 |

The events reduced mean absolute error by **76.1% for this frame pair**. This single comparison does not establish performance across sequences or on physical sensors.

## Reference

Elias Mueggler, Henri Rebecq, Guillermo Gallego, Tobi Delbruck and Davide Scaramuzza. [The Event-Camera Dataset and Simulator: Event-based Data for Pose Estimation, Visual Odometry, and SLAM](https://arxiv.org/abs/1610.08336). Use the dataset authors' distribution and citation terms when working with their sequences.

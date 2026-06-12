# Dataset Description

## Overview

This synthetic dataset represents digital planetarium show runs using multi-projector dome systems. Each row describes one show or calibration run with information known before the post-show alignment check, including projector model, dome sector, lamp or laser hours, thermal warm-up, HVAC mode, show duration, brightness profile, edge-blend complexity, calibration age, audience heat load, and maintenance notes.

The target is `alignment_drift_arcmin`, the absolute angular alignment drift in arcminutes measured after the show. Values are nonnegative and right-skewed: many runs have tiny drift, while a smaller number drift more because of thermal expansion, aging optical mounts, high brightness sequences, airflow changes, projector warm-up imbalance, or old calibration.

The dataset is fully synthetic. It contains no real planetarium, vendor, audience, show-title, calibration, or proprietary equipment data.

## File Structure

| File | Rows | Description |
|---|---:|---|
| `data.csv` | 8,100 | One row per synthetic planetarium dome show or calibration run. Each row includes a raw `show_id`, schedule and dome context, projector and optical-path attributes, show brightness and motion profile, thermal and HVAC readings, calibration history, pipe-delimited maintenance notes, the labeled target `alignment_drift_arcmin`, and several post-show measurement fields documented as leakage columns for the challenge preparation step. |

Each row represents the raw run record before it is converted into public train/test challenge files. The public challenge preparation script removes post-show leakage fields, remaps raw show IDs to opaque public IDs, shuffles rows, and splits the data into public training rows, public test rows, a sample submission file, and private answers for grading.

## Features

| Column | Type | Description |
|---|---:|---|
| show_id | string | Unique raw show-run identifier. |
| show_date | string | Show or calibration date in ISO format. |
| show_time | string | Scheduled local show time in HH:MM format. |
| weekday | int | Day of week, Monday=0 through Sunday=6. |
| dome_sector | string | Synthetic dome sector covered by the projector. |
| projector_model | string | Synthetic projector model family. |
| light_source | string | Light source type such as laser, xenon, LED, or hybrid. |
| mount_type | string | Projector mount or optical bench configuration. |
| content_type | string | Show content category. |
| show_duration_min | float | Programmed show duration. |
| avg_brightness_pct | float | Average projected brightness. |
| peak_brightness_pct | float | Peak projected brightness. |
| high_motion_fraction | float | Fraction of show with high apparent motion. |
| edge_blend_complexity | int | Edge-blend complexity score from 1 to 5. |
| starfield_density | int | Synthetic starfield point density level. |
| projector_warmup_min | float | Warm-up time before show start. |
| lamp_laser_hours | int | Hours on the light source. |
| optical_mount_age_days | int | Days since optical mount service or replacement. |
| last_alignment_days | int | Days since full alignment calibration. |
| pre_show_focus_score | float | Pre-show focus health score from 0 to 1. |
| pre_show_temp_c | float | Projector bay temperature before show. |
| post_warmup_temp_c | float | Projector bay temperature after warm-up but before show. |
| hvac_mode | string | Current HVAC mode. |
| hvac_airflow_mps | float | Airflow speed near the projector bay. |
| audience_count | int | Audience count for the run. |
| outside_temp_c | float | Outdoor temperature context. |
| outside_humidity_pct | float | Outdoor humidity context. |
| operator_experience_months | int | Operator experience with this dome system. |
| maintenance_flags | string | Pipe-delimited pre-show maintenance notes. |
| alignment_drift_arcmin | float | Target variable: absolute angular alignment drift after the run. |
| post_show_recalibration_arcmin | float | Post-show leakage column included for challenge preparation and leakage-removal testing. |
| measured_blend_error_px | float | Post-show leakage column included for challenge preparation and leakage-removal testing. |
| alignment_alarm_triggered | int | Post-show leakage column included for challenge preparation and leakage-removal testing. |
| technician_trim_minutes | float | Post-show leakage column included for challenge preparation and leakage-removal testing. |

## Notes

The raw dataset deliberately includes post-show columns so a challenge prepare script can remove leakage before exposing public train and test files to solvers. The leakage columns are `post_show_recalibration_arcmin`, `measured_blend_error_px`, `alignment_alarm_triggered`, and `technician_trim_minutes`.

Several fields require careful handling:

- `pre_show_focus_score` contains meaningful missing values for runs without a pre-show focus check.
- `show_time`, `weekday`, and `show_date` contain cyclic and operational schedule information.
- `maintenance_flags` is pipe-delimited and may contain multiple pre-show notes.
- `alignment_drift_arcmin` is nonnegative and right-skewed, making a log-transformed target useful.

## License and Source

License: CC0 1.0 Public Domain.

Source: Synthetic dataset generated locally with a deterministic script and fixed random seed. No external source data was used.


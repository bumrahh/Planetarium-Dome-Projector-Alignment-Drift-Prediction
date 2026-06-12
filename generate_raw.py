from pathlib import Path

import numpy as np
import pandas as pd


def main() -> None:
    rng = np.random.default_rng(24680)
    n = 8100

    sectors = np.array(["north_low", "north_high", "south_low", "south_high", "zenith", "horizon_ring"])
    models = np.array(["DomeRay_4K", "NebulaLux", "SkyForge", "ArcBeam", "ZenithPro"])
    sources = np.array(["laser", "xenon", "led", "hybrid"])
    mounts = np.array(["fixed_truss", "floating_plate", "optical_bench", "service_arm"])
    contents = np.array(["star_tour", "fulldome_film", "live_sky", "laser_show", "education", "calibration"])
    hvac_modes = np.array(["normal", "quiet", "high_airflow", "dehumidify", "maintenance"])
    flags = np.array(["mount_creep", "blend_touchup_due", "fan_noise", "focus_skip", "filter_due", "lens_cleaned", "thermal_watch"])

    start = np.datetime64("2025-01-01")
    days = rng.integers(0, 365, size=n)
    dates = start + days.astype("timedelta64[D]")
    dt = pd.to_datetime(dates)
    weekday = dt.weekday.to_numpy()

    hour = rng.choice(np.arange(8, 23), size=n, p=np.array([4, 5, 6, 7, 8, 9, 9, 9, 8, 8, 8, 7, 5, 4, 3]) / 100)
    minute = rng.choice([0, 15, 30, 45], size=n)
    show_time = np.array([f"{h:02d}:{m:02d}" for h, m in zip(hour, minute)])

    dome_sector = rng.choice(sectors, size=n, p=[0.17, 0.15, 0.17, 0.15, 0.18, 0.18])
    projector_model = rng.choice(models, size=n, p=[0.23, 0.20, 0.20, 0.19, 0.18])
    light_source = rng.choice(sources, size=n, p=[0.38, 0.22, 0.24, 0.16])
    mount_type = rng.choice(mounts, size=n, p=[0.34, 0.22, 0.28, 0.16])
    content_type = rng.choice(contents, size=n, p=[0.21, 0.24, 0.18, 0.11, 0.20, 0.06])

    duration_base = pd.Series(content_type).map(
        {"star_tour": 38, "fulldome_film": 46, "live_sky": 32, "laser_show": 28, "education": 35, "calibration": 18}
    ).to_numpy()
    show_duration_min = np.round(np.clip(rng.normal(duration_base, 7, n), 8, 80), 1)
    avg_brightness_pct = np.round(np.clip(rng.normal(52, 14, n) + (content_type == "laser_show") * 18 + (content_type == "calibration") * -20, 8, 98), 1)
    peak_brightness_pct = np.round(np.clip(avg_brightness_pct + rng.gamma(1.8, 8, n), 12, 100), 1)
    high_motion_fraction = np.round(np.clip(rng.beta(2.0, 4.0, n) + (content_type == "fulldome_film") * 0.16 + (content_type == "laser_show") * 0.22, 0, 1), 3)
    edge_blend_complexity = rng.choice([1, 2, 3, 4, 5], size=n, p=[0.12, 0.20, 0.31, 0.24, 0.13])
    starfield_density = rng.choice([1, 2, 3, 4, 5], size=n, p=[0.10, 0.18, 0.34, 0.25, 0.13])
    projector_warmup_min = np.round(np.clip(rng.normal(28, 9, n) + (light_source == "xenon") * 8 - (light_source == "led") * 6, 2, 70), 1)
    lamp_laser_hours = rng.integers(40, 9000, size=n)
    optical_mount_age_days = rng.integers(10, 1600, size=n)
    last_alignment_days = rng.integers(1, 460, size=n)
    pre_show_focus_score = np.clip(rng.beta(7.2, 1.8, n) - lamp_laser_hours * 0.000025 - optical_mount_age_days * 0.000035, 0.05, 1.0)
    pre_show_focus_score[rng.random(n) < 0.055] = np.nan

    seasonal = 5.5 * np.sin((days - 110) / 365 * 2 * np.pi)
    outside_temp_c = np.round(np.clip(16 + seasonal + rng.normal(0, 8, n), -8, 38), 1)
    outside_humidity_pct = np.round(np.clip(55 + 14 * np.sin((days - 45) / 365 * 2 * np.pi) + rng.normal(0, 14, n), 12, 98), 1)
    pre_show_temp_c = np.round(np.clip(20.5 + outside_temp_c * 0.08 + rng.normal(0, 1.7, n), 15, 29), 1)
    post_warmup_temp_c = np.round(np.clip(pre_show_temp_c + projector_warmup_min * 0.055 + avg_brightness_pct * 0.022 + (light_source == "xenon") * 2.3 + rng.normal(0, 1.0, n), 17, 39), 1)
    hvac_mode = rng.choice(hvac_modes, size=n, p=[0.50, 0.18, 0.16, 0.10, 0.06])
    hvac_airflow_mps = np.round(np.clip(rng.normal(0.55, 0.20, n) + (hvac_mode == "high_airflow") * 0.45 + (hvac_mode == "quiet") * -0.18, 0.05, 1.8), 2)
    audience_count = rng.poisson(60 + (hour >= 17) * 45 + (weekday >= 5) * 55 + (content_type == "education") * -20, size=n)
    operator_experience_months = rng.integers(1, 180, size=n)

    flag_strings = []
    for i in range(n):
        probs = np.array([0.08, 0.11, 0.07, 0.09, 0.10, 0.08, 0.09])
        probs += (optical_mount_age_days[i] > 1000) * np.array([0.18, 0.06, 0, 0, 0, 0, 0.08])
        probs += (last_alignment_days[i] > 280) * np.array([0, 0.18, 0, 0, 0, 0, 0])
        probs += (projector_warmup_min[i] < 14) * np.array([0, 0, 0, 0.15, 0, 0, 0.05])
        picked = flags[rng.random(len(flags)) < probs]
        flag_strings.append("|".join(picked) if len(picked) else "none")

    model_effect = pd.Series(projector_model).map({"DomeRay_4K": 0.05, "NebulaLux": 0.12, "SkyForge": 0.16, "ArcBeam": 0.22, "ZenithPro": -0.03}).to_numpy()
    mount_effect = pd.Series(mount_type).map({"fixed_truss": 0.08, "floating_plate": 0.34, "optical_bench": -0.04, "service_arm": 0.24}).to_numpy()
    source_effect = pd.Series(light_source).map({"laser": 0.05, "xenon": 0.30, "led": -0.06, "hybrid": 0.14}).to_numpy()
    sector_effect = pd.Series(dome_sector).map({"zenith": 0.08, "horizon_ring": 0.20, "north_low": 0.10, "north_high": 0.14, "south_low": 0.11, "south_high": 0.16}).to_numpy()

    focus_penalty = (1 - np.nan_to_num(pre_show_focus_score, nan=0.62)) * 1.8
    thermal_delta = np.maximum(0, post_warmup_temp_c - pre_show_temp_c)
    thermal_stress = thermal_delta * 0.20 + np.maximum(0, post_warmup_temp_c - 27) * 0.18
    content_stress = show_duration_min * 0.012 + avg_brightness_pct * 0.006 + peak_brightness_pct * 0.005 + high_motion_fraction * 0.55
    wear_stress = lamp_laser_hours * 0.000055 + optical_mount_age_days * 0.00045 + last_alignment_days * 0.0022
    airflow_stress = np.abs(hvac_airflow_mps - 0.45) * 0.38 + (hvac_mode == "maintenance") * 0.36
    blend_stress = edge_blend_complexity * 0.13 + starfield_density * 0.06
    audience_stress = audience_count * 0.0018
    operator_effect = np.maximum(0, 24 - operator_experience_months) * 0.008
    flag_effect = np.array([
        0.55 * ("mount_creep" in s)
        + 0.42 * ("blend_touchup_due" in s)
        + 0.20 * ("fan_noise" in s)
        + 0.35 * ("focus_skip" in s)
        + 0.18 * ("filter_due" in s)
        - 0.08 * ("lens_cleaned" in s)
        + 0.30 * ("thermal_watch" in s)
        for s in flag_strings
    ])

    latent = (
        -1.15
        + model_effect
        + mount_effect
        + source_effect
        + sector_effect
        + focus_penalty
        + thermal_stress
        + content_stress
        + wear_stress
        + airflow_stress
        + blend_stress
        + audience_stress
        + operator_effect
        + flag_effect
        + rng.normal(0, 0.45, n)
    )
    alignment_drift_arcmin = np.round(np.clip(latent + rng.gamma(1.25, 0.28, n), 0, 18), 3)

    post_show_recalibration_arcmin = np.round(np.clip(alignment_drift_arcmin * rng.uniform(0.35, 0.80, n) + rng.normal(0, 0.05, n), 0, None), 3)
    measured_blend_error_px = np.round(np.clip(alignment_drift_arcmin * rng.uniform(2.5, 6.5, n) + rng.normal(0, 0.7, n), 0, None), 2)
    alignment_alarm_triggered = (alignment_drift_arcmin > rng.normal(3.2, 0.5, n)).astype(int)
    technician_trim_minutes = np.round(np.clip(alignment_drift_arcmin * rng.uniform(1.8, 4.5, n) + rng.normal(0, 0.8, n), 0, None), 2)

    data = pd.DataFrame(
        {
            "show_id": [f"show_raw_{i:05d}" for i in range(n)],
            "show_date": dt.strftime("%Y-%m-%d"),
            "show_time": show_time,
            "weekday": weekday,
            "dome_sector": dome_sector,
            "projector_model": projector_model,
            "light_source": light_source,
            "mount_type": mount_type,
            "content_type": content_type,
            "show_duration_min": show_duration_min,
            "avg_brightness_pct": avg_brightness_pct,
            "peak_brightness_pct": peak_brightness_pct,
            "high_motion_fraction": high_motion_fraction,
            "edge_blend_complexity": edge_blend_complexity,
            "starfield_density": starfield_density,
            "projector_warmup_min": projector_warmup_min,
            "lamp_laser_hours": lamp_laser_hours,
            "optical_mount_age_days": optical_mount_age_days,
            "last_alignment_days": last_alignment_days,
            "pre_show_focus_score": np.round(pre_show_focus_score, 3),
            "pre_show_temp_c": pre_show_temp_c,
            "post_warmup_temp_c": post_warmup_temp_c,
            "hvac_mode": hvac_mode,
            "hvac_airflow_mps": hvac_airflow_mps,
            "audience_count": audience_count,
            "outside_temp_c": outside_temp_c,
            "outside_humidity_pct": outside_humidity_pct,
            "operator_experience_months": operator_experience_months,
            "maintenance_flags": flag_strings,
            "alignment_drift_arcmin": alignment_drift_arcmin,
            "post_show_recalibration_arcmin": post_show_recalibration_arcmin,
            "measured_blend_error_px": measured_blend_error_px,
            "alignment_alarm_triggered": alignment_alarm_triggered,
            "technician_trim_minutes": technician_trim_minutes,
        }
    )

    out = Path(__file__).resolve().parent / "data.csv"
    data.to_csv(out, index=False)
    print(f"wrote {out} with {len(data)} rows")


if __name__ == "__main__":
    main()


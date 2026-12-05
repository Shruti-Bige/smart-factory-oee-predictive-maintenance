-- View 1: OEE (Availability x Performance x Quality) & Failure Cost by Machine and Shift
DROP VIEW IF EXISTS vw_oee_financial_summary;

CREATE VIEW vw_oee_financial_summary AS
WITH telemetry_metrics AS (
    SELECT
        f.machine_id,
        m.production_line,
        m.machine_model,
        m.quality_tier,
        s.shift_name,
        COUNT(*) AS total_cycles,
        SUM(f.machine_failure) AS total_failures,
        SUM(CASE WHEN f.risk_tier = 'High' THEN 1 ELSE 0 END) AS high_risk_alerts,
        ROUND(AVG(f.tool_wear_min), 1) AS avg_tool_wear_min,
        -- Assume each unplanned failure causes 4.5 hours (270 mins) of downtime
        SUM(f.machine_failure) * 4.5 AS unplanned_downtime_hrs,
        -- Financial Loss = (Downtime Hours * Hourly Output Value) + (Failures * Repair Cost * Shift Multiplier)
        ROUND(SUM(
            (f.machine_failure * 4.5 * m.hourly_output_val_eur) +
            (f.machine_failure * m.avg_repair_cost_eur * s.labor_cost_multiplier)
        ), 2) AS total_downtime_loss_eur
    FROM fact_telemetry_scored f
    JOIN dim_machines m ON f.machine_id = m.machine_id
    JOIN dim_shifts s ON f.shift_id = s.shift_id
    GROUP BY f.machine_id, m.production_line, m.machine_model, m.quality_tier, s.shift_name
)
SELECT
    machine_id,
    production_line,
    machine_model,
    quality_tier,
    shift_name,
    total_cycles,
    total_failures,
    high_risk_alerts,
    avg_tool_wear_min,
    unplanned_downtime_hrs,
    total_downtime_loss_eur,
    -- OEE Components (Availability * Performance * Quality)
    ROUND((1.0 - (unplanned_downtime_hrs / (total_cycles * 0.25))) * 100, 2) AS availability_pct,
    94.50 AS performance_pct,
    ROUND((1.0 - (CAST(total_failures AS FLOAT) / total_cycles)) * 100, 2) AS quality_pct,
    ROUND(
        (1.0 - (unplanned_downtime_hrs / (total_cycles * 0.25))) *
        0.945 *
        (1.0 - (CAST(total_failures AS FLOAT) / total_cycles)) * 100,
    2) AS oee_pct
FROM telemetry_metrics;

-- View 2: Failure Root-Cause Breakdown
DROP VIEW IF EXISTS vw_failure_root_causes;

CREATE VIEW vw_failure_root_causes AS
SELECT
    m.production_line,
    SUM(f.heat_dissipation_failure) AS heat_dissipation_failures,
    SUM(f.tool_wear_failure) AS tool_wear_failures,
    SUM(f.overstrain_failure) AS overstrain_failures,
    SUM(f.power_failure) AS power_failures,
    SUM(f.random_failure) AS random_failures,
    SUM(f.machine_failure) AS total_failures
FROM fact_telemetry_scored f
JOIN dim_machines m ON f.machine_id = m.machine_id
GROUP BY m.production_line;

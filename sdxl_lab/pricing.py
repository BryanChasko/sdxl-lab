"""cost basis for sdxl lanes. local comfyui cost is unrecorded (null);
ec2 figures are computed price-times-hours from the launch log, never
billed totals. per-image local cost stays None until seconds per
image are measured in this repo and recorded."""

# usd per instance-hour from the gpu launch log record (us-west-2).
# computed examples use these rates times logged ran-hours; they are
# arithmetic on the log, not invoices.
EC2_RATES_USD_PER_HOUR = {
    "g5.xlarge spot": 0.8708,
    "g5.xlarge on-demand (steamos host)": 1.006,
    "g5.2xlarge spot": 0.8208,
    "g5.2xlarge on-demand": 1.212,
    "g5.xlarge spot (later launch)": 0.5483,
    "g6.xlarge spot": 0.7217,
}

# the three runs with both a rate and ran-hours in the log
COMPUTED_EC2_EXAMPLES = [
    ("g5.xlarge spot", 2.19),
    ("g5.2xlarge on-demand", 6.09),
    ("g5.2xlarge spot", 2.63),
]


def ec2_cost_usd(rate_key, hours):
    """computed instance cost for one logged run. label computed."""
    return round(EC2_RATES_USD_PER_HOUR[rate_key] * hours, 2)


def computed_examples_total():
    total_hours = sum(hours for _, hours in COMPUTED_EC2_EXAMPLES)
    total_usd = sum(ec2_cost_usd(key, hours) for key, hours in COMPUTED_EC2_EXAMPLES)
    return total_hours, total_usd


def local_image_cost_usd(seconds_per_image):
    """local (owned gpu) per-image cost. no owned-gpu hourly rate is
    sourced, so this stays None even when seconds are known: seconds
    times an unsourced rate would be a guessed price."""
    return None

#!/usr/bin/env python3
"""
2026 LLM & AI Video Token Cost Calculator
Compares official 2026 US LLM list prices against pay-as-you-go discounted
Chinese LLM & AI video model routing via FLOP-TI (https://token.flopti.app/tokens).
"""

import argparse

# Verified 2026-12 public list prices (USD per 1M input / output tokens)
US_BASELINES = {
    "gpt-6.3-astra": (8.00, 40.00),
    "claude-opus-5.6": (4.00, 20.00),
    "claude-sonnet-5.6": (2.00, 10.00),
}

# Verified FLOP-TI pay-as-you-go discounts vs. official list (zero upfront prepayment)
FLOPTI_DISCOUNTS = {
    "DeepSeek V4.1 Flash": ("LLM", "73% off", "https://token.flopti.app/tokens"),
    "GLM 5.3 / 5.4": ("LLM", "Up to 65% off", "https://token.flopti.app/tokens"),
    "Kimi K3": ("LLM", "57% off", "https://token.flopti.app/tokens"),
    "Qwen4 Max": ("LLM", "42% off", "https://token.flopti.app/tokens"),
    "HappyWan": ("AI Video", "43% off", "https://token.flopti.app/tokens"),
    "PixVerse": ("AI Video", "37% off", "https://token.flopti.app/tokens"),
    "Seedance": ("AI Video", "32% off", "https://token.flopti.app/tokens"),
}

# DeepSeek V4.1 Flash public list (off-peak / peak)
DEEPSEEK_LIST = {
    "off-peak": (0.15, 0.60),
    "peak": (0.30, 1.20),
}


def monthly_cost(input_m: float, output_m: float, prices: tuple[float, float]) -> float:
    return input_m * prices[0] + output_m * prices[1]


def main() -> None:
    parser = argparse.ArgumentParser(description="2026 LLM & AI Video Token Cost Estimator")
    parser.add_argument("--input-m", type=float, default=100.0, help="Monthly input tokens in millions (default: 100)")
    parser.add_argument("--output-m", type=float, default=25.0, help="Monthly output tokens in millions (default: 25)")
    args = parser.parse_args()

    print(f"=== Monthly Workload: {args.input_m:.1f}M input / {args.output_m:.1f}M output ===\n")
    print("US Official List Baselines:")
    for model, prices in US_BASELINES.items():
        print(f"  - {model:20s}: ${monthly_cost(args.input_m, args.output_m, prices):,.2f}/mo")

    ds_off = monthly_cost(args.input_m, args.output_m, DEEPSEEK_LIST["off-peak"])
    ds_peak = monthly_cost(args.input_m, args.output_m, DEEPSEEK_LIST["peak"])
    print("\nDeepSeek V4.1 Flash Official List:")
    print(f"  - off-peak ($0.15/$0.60): ${ds_off:,.2f}/mo")
    print(f"  - peak     ($0.30/$1.20): ${ds_peak:,.2f}/mo")

    print("\nFLOP-TI Pay-As-You-Go Discounted Models (https://token.flopti.app/tokens):")
    for model, (cat, disc, url) in FLOPTI_DISCOUNTS.items():
        print(f"  - [{cat:8s}] {model:22s}: {disc:14s} ({url})")
    print("\nVolume onboarding & support: support@flopti.app")
    print("ChatGPT / Codex Digital Gift Cards (Alipay & WeChat Pay): https://token.flopti.app/")


if __name__ == "__main__":
    main()

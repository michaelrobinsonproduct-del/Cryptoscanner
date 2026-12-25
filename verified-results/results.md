# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T10:31:24.597512+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51770086795
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6e9232452eb8cf46a5044c9a7e67026c990d6742 (atomic ledger/results publication)
**Ledger generation:** 5368 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03904 | 91.756 | 90.504 | +7.52% | +0.90% | 0.67x | 2.6 | 2026-12-25T10:31:17.067330+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZEC/USD | 824.02 | 85.876 | 65.570 | +1.96% | +1.06% | 2.62x | 6.3 | 2026-12-25T10:31:17.067330+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | BAT/USD | 0.06825 | 85.223 | 69.930 | +8.97% | +0.06% | 4.32x | 16.1 | 2026-12-25T10:31:17.067330+00:00 | Not calibrated | STRONG 83/100 | HIGH 66/100 | Watch | WATCH |
| 4 | ETH/USD | 1614.33 | 80.140 | 78.817 | +3.46% | +0.75% | 0.76x | 0.7 | 2026-12-25T10:31:17.067330+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SUI/USD | 0.6003 | 77.023 | 74.569 | +2.91% | +0.13% | 1.18x | 1.7 | 2026-12-25T10:31:17.067330+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 6 | JTO/USD | 0.18413 | 73.814 | 67.390 | +11.25% | +1.36% | 0.96x | 17.9 | 2026-12-25T10:31:17.067330+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.686 | 69.083 | 67.705 | +4.22% | +0.19% | 1.04x | 9.3 | 2026-12-25T10:31:17.067330+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0511239 | 66.950 | 66.114 | +1.89% | +0.42% | 0.88x | 4.2 | 2026-12-25T10:31:17.067330+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XRP/USD | 0.82782 | 65.639 | 69.105 | +2.14% | +0.25% | 0.53x | 1.8 | 2026-12-25T10:31:17.067330+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 50450.1 | 65.399 | 73.024 | +2.58% | +0.20% | 0.14x | 0.0 | 2026-12-25T10:31:17.067330+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | CC/USD | 0.0841 | 63.079 | 50.206 | +1.94% | -0.10% | 2.33x | 1.2 | 2026-12-25T10:31:17.067330+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 12 | SOL/USD | 62.48 | 61.738 | 68.957 | +2.11% | +0.27% | 0.14x | 1.6 | 2026-12-25T10:31:17.067330+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 90.504 | 0.03904 | +0.90% | 0.67x |
| 2 | ETH/USD | 78.817 | 1614.33 | +0.75% | 0.76x |
| 3 | SUI/USD | 74.569 | 0.6003 | +0.13% | 1.18x |
| 4 | XBT/USD | 73.024 | 50450.1 | +0.20% | 0.14x |
| 5 | BAT/USD | 69.930 | 0.06825 | +0.06% | 4.32x |
| 6 | XRP/USD | 69.105 | 0.82782 | +0.25% | 0.53x |
| 7 | SOL/USD | 68.957 | 62.48 | +0.27% | 0.14x |
| 8 | DGAI/USD | 67.705 | 0.686 | +0.19% | 1.04x |
| 9 | JTO/USD | 67.390 | 0.18413 | +1.36% | 0.96x |
| 10 | XDG/USD | 66.114 | 0.0511239 | +0.42% | 0.88x |
| 11 | ZEC/USD | 65.570 | 824.02 | +1.06% | 2.62x |
| 12 | CC/USD | 50.206 | 0.0841 | -0.10% | 2.33x |

The baseline ordering is over this same confirmed WATCH pool, not an independent full-market baseline scan.
The separate legacy-inspired scanner publishes its own WATCH signals in a later, read-only GitHub artifact linked by this paper run ID.

**30%+ in 48h probability:** NOT CALIBRATED. The separate signal-confidence index (0–100) expresses current setup strength, NOT odds of a gain. Risk varies by spread, momentum and volume; every candidate remains speculative. The action is a research consideration, not an executed or authorized trade. A more substantial entry requires independently qualified held-out calibration.

## Learning and coverage

| Forward horizon | Evidence status | Verified matured / hits |
|---|---|---|
| 1h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 6h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 24h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 48h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |

- Persisted scans: 5368; predictions: 52114; observations: 3241714.
- Matured sampled outcomes across 1/6/24/48h: 155061; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51770086795 · **Generation:** 5368 · **Legacy run:** 51770086795
**Main quote time:** 2026-12-25T10:31:24.597512+00:00 · **Legacy report time:** 2026-12-25T10:31:54.633804+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03904 | 91.76 | +0.90% | 0.67x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZEC/USD | 824.02 | 85.88 | +1.06% | 2.62x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | BAT/USD ⭐ | 0.06825 | 85.22 | +0.06% | 4.32x | STRONG 93/100 | HIGH 66/100 | Watch |
| 4 | ETH/USD | 1614.33 | 80.14 | +0.75% | 0.76x | STRONG 70/100 | HIGH 62/100 | Watch |
| 5 | SUI/USD ⭐ | 0.6003 | 77.02 | +0.13% | 1.18x | STRONG 74/100 | HIGH 62/100 | Watch |
| 6 | JTO/USD | 0.18413 | 73.81 | +1.36% | 0.96x | MODERATE 62/100 | VERY_HIGH 80/100 | Watch |
| 7 | DGAI/USD ⭐ | 0.686 | 69.08 | +0.19% | 1.04x | STRONG 70/100 | HIGH 62/100 | Watch |
| 8 | XDG/USD | 0.0511239 | 66.95 | +0.42% | 0.88x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 9 | XRP/USD | 0.82782 | 65.64 | +0.25% | 0.53x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD | 50450.1 | 65.40 | +0.20% | 0.14x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 11 | CC/USD | 0.0841 | 63.08 | -0.10% | 2.33x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 12 | SOL/USD | 62.48 | 61.74 | +0.27% | 0.14x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.6007 | 82.25 | +0.13% | 1.18x | 8439 | STRONG 76/100 | HIGH 62/100 | Watch |
| 2 | BAT/USD ⭐ | 0.06825 | 79.97 | +0.06% | 4.32x | 3580 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.68548 | 78.44 | +0.19% | 1.04x | 43399 | MODERATE 69/100 | HIGH 68/100 | Watch |

**Same-run overlap:** BAT/USD, SUI/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

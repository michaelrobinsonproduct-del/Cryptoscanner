# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T20:08:02.379559+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47695322776
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** a5fbd03b19aa4fd53307df9a9b6383cf0ffa351b (atomic ledger/results publication)
**Ledger generation:** 3290 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 46755.6 | 117.138 | 99.904 | +8.66% | +0.68% | 2.38x | 0.2 | 2026-12-06T20:07:54.437993+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 62.1 | 116.704 | 99.195 | +9.81% | +0.50% | 5.76x | 1.6 | 2026-12-06T20:07:54.437993+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | QNT/USD | 120.71 | 111.599 | 93.423 | +8.01% | +0.64% | 40.28x | 7.5 | 2026-12-06T20:07:54.437993+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TAO/USD | 157.5969 | 110.672 | 96.997 | +9.35% | +0.86% | 1.94x | 6.0 | 2026-12-06T20:07:54.437993+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | LTC/USD | 34.12 | 108.622 | 92.887 | +5.83% | +0.15% | 3.37x | 5.9 | 2026-12-06T20:07:54.437993+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.9832 | 108.299 | 92.975 | +5.90% | +0.28% | 2.39x | 6.7 | 2026-12-06T20:07:54.437993+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XRP/USD | 0.77768 | 104.783 | 92.722 | +5.51% | +0.51% | 1.95x | 1.7 | 2026-12-06T20:07:54.437993+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XDG/USD | 0.0492788 | 102.884 | 99.838 | +10.76% | -0.24% | 1.43x | 0.3 | 2026-12-06T20:07:54.437993+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 9 | INJ/USD | 5.39 | 102.020 | 97.218 | +10.47% | -0.28% | 1.62x | 5.6 | 2026-12-06T20:07:54.437993+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ETH/USD | 1453.6 | 101.268 | 99.966 | +9.47% | +0.41% | 0.92x | 0.1 | 2026-12-06T20:07:54.437993+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.712 | 99.322 | 87.740 | +6.83% | +0.26% | 2.03x | 3.5 | 2026-12-06T20:07:54.437993+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | HYPE/USD | 62.39 | 96.157 | 97.020 | +6.23% | -0.08% | 0.95x | 3.2 | 2026-12-06T20:07:54.437993+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.966 | 1453.6 | +0.41% | 0.92x |
| 2 | XBT/USD | 99.904 | 46755.6 | +0.68% | 2.38x |
| 3 | XDG/USD | 99.838 | 0.0492788 | -0.24% | 1.43x |
| 4 | SOL/USD | 99.195 | 62.1 | +0.50% | 5.76x |
| 5 | INJ/USD | 97.218 | 5.39 | -0.28% | 1.62x |
| 6 | HYPE/USD | 97.020 | 62.39 | -0.08% | 0.95x |
| 7 | TAO/USD | 96.997 | 157.5969 | +0.86% | 1.94x |
| 8 | QNT/USD | 93.423 | 120.71 | +0.64% | 40.28x |
| 9 | NEAR/USD | 92.975 | 2.9832 | +0.28% | 2.39x |
| 10 | LTC/USD | 92.887 | 34.12 | +0.15% | 3.37x |
| 11 | XRP/USD | 92.722 | 0.77768 | +0.51% | 1.95x |
| 12 | AVAX/USD | 87.740 | 5.712 | +0.26% | 2.03x |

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

- Persisted scans: 3290; predictions: 30441; observations: 1995386.
- Matured sampled outcomes across 1/6/24/48h: 85660; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 582 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47695322776 · **Generation:** 3290 · **Legacy run:** 47695322776
**Main quote time:** 2026-12-06T20:08:02.379559+00:00 · **Legacy report time:** 2026-12-06T20:08:41.016260+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 46755.6 | 117.14 | +0.68% | 2.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 62.1 | 116.70 | +0.50% | 5.76x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | QNT/USD | 120.71 | 111.60 | +0.64% | 40.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD ⭐ | 157.5969 | 110.67 | +0.86% | 1.94x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | LTC/USD ⭐ | 34.12 | 108.62 | +0.15% | 3.37x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.9832 | 108.30 | +0.28% | 2.39x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XRP/USD ⭐ | 0.77768 | 104.78 | +0.51% | 1.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | XDG/USD | 0.0492788 | 102.88 | -0.24% | 1.43x | STRONG 70/100 | HIGH 61/100 | Watch |
| 9 | INJ/USD | 5.39 | 102.02 | -0.28% | 1.62x | STRONG 70/100 | HIGH 61/100 | Watch |
| 10 | ETH/USD | 1453.6 | 101.27 | +0.41% | 0.92x | STRONG 80/100 | HIGH 62/100 | Watch |
| 11 | AVAX/USD ⭐ | 5.712 | 99.32 | +0.26% | 2.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 12 | HYPE/USD | 62.39 | 96.16 | -0.08% | 0.95x | MODERATE 53/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 62.12 | 100.00 | +0.50% | 5.76x | 59203 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 46766.9 | 100.00 | +0.68% | 2.38x | 198111 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.77782 | 100.00 | +0.51% | 1.95x | 48411 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 34.15 | 96.72 | +0.15% | 3.37x | 18710 | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | NIGHT/USD | 0.0452 | 94.49 | +0.31% | 2.84x | 27138 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | NEAR/USD ⭐ | 2.982 | 93.66 | +0.28% | 2.39x | 24323 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | AVAX/USD ⭐ | 5.719 | 91.60 | +0.26% | 2.03x | 5611 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | TAO/USD ⭐ | 157.7548 | 91.33 | +0.86% | 1.94x | 11580 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | ADA/USD | 0.129203 | 88.77 | +0.14% | 1.45x | 13108 | STRONG 79/100 | HIGH 55/100 | Watch |
| 10 | UNI/USD | 4.0305 | 86.47 | +0.10% | 1.22x | 11285 | MODERATE 68/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XBT/USD, SOL/USD, TAO/USD, LTC/USD, NEAR/USD, XRP/USD, AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

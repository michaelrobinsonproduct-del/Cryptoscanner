# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T04:12:58.917237+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46807823692
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 103961346c5e22240d7de3e9c2fd5a15a7137b8d (atomic ledger/results publication)
**Ledger generation:** 2680 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 398.44 | 71.623 | 70.130 | +2.65% | +1.41% | 0.44x | 6.8 | 2026-12-02T04:12:50.997168+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ETH/USD | 1667.78 | 70.959 | 57.552 | +0.37% | +0.21% | 2.24x | 0.1 | 2026-12-02T04:12:50.997168+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | LINK/USD | 8.93803 | 62.704 | 55.304 | +0.36% | +0.16% | 1.66x | 4.5 | 2026-12-02T04:12:50.997168+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0591204 | 60.900 | 58.054 | +0.75% | +0.18% | 1.20x | 0.2 | 2026-12-02T04:12:50.997168+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XBT/USD | 59954.2 | 58.854 | 58.723 | +0.53% | +0.11% | 0.96x | 0.0 | 2026-12-02T04:12:50.997168+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 6 | PEAQ/USD | 0.02429 | 57.167 | 55.890 | +3.89% | +0.29% | 0.98x | 4.1 | 2026-12-02T04:12:50.997168+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | W/USD | 0.009054 | 57.039 | 39.153 | +1.40% | +0.58% | 2.52x | 5.5 | 2026-12-02T04:12:50.997168+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 8 | WLFI/USD | 0.01469 | 54.671 | 55.904 | +3.23% | +0.14% | 0.81x | 6.8 | 2026-12-02T04:12:50.997168+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XLM/USD | 0.123701 | 52.749 | 52.160 | +0.25% | +0.17% | 0.98x | 0.1 | 2026-12-02T04:12:50.997168+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SKY/USD | 0.05223 | 49.214 | 50.226 | +2.86% | +0.29% | 0.75x | 9.6 | 2026-12-02T04:12:50.997168+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 11 | LTC/USD | 43.15 | 48.892 | 53.384 | +0.77% | -0.12% | 0.61x | 2.3 | 2026-12-02T04:12:50.997168+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.289877 | 45.518 | 46.866 | +0.56% | +0.10% | 0.81x | 0.0 | 2026-12-02T04:12:50.997168+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 70.130 | 398.44 | +1.41% | 0.44x |
| 2 | XBT/USD | 58.723 | 59954.2 | +0.11% | 0.96x |
| 3 | XDG/USD | 58.054 | 0.0591204 | +0.18% | 1.20x |
| 4 | ETH/USD | 57.552 | 1667.78 | +0.21% | 2.24x |
| 5 | WLFI/USD | 55.904 | 0.01469 | +0.14% | 0.81x |
| 6 | PEAQ/USD | 55.890 | 0.02429 | +0.29% | 0.98x |
| 7 | LINK/USD | 55.304 | 8.93803 | +0.16% | 1.66x |
| 8 | LTC/USD | 53.384 | 43.15 | -0.12% | 0.61x |
| 9 | XLM/USD | 52.160 | 0.123701 | +0.17% | 0.98x |
| 10 | SKY/USD | 50.226 | 0.05223 | +0.29% | 0.75x |
| 11 | TRX/USD | 46.866 | 0.289877 | +0.10% | 0.81x |
| 12 | W/USD | 39.153 | 0.009054 | +0.58% | 2.52x |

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

- Persisted scans: 2680; predictions: 24272; observations: 1624816.
- Matured sampled outcomes across 1/6/24/48h: 65658; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 272 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46807823692 · **Generation:** 2680 · **Legacy run:** 46807823692
**Main quote time:** 2026-12-02T04:12:58.917237+00:00 · **Legacy report time:** 2026-12-02T04:13:51.163980+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 398.44 | 71.62 | +1.41% | 0.44x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 2 | ETH/USD ⭐ | 1667.78 | 70.96 | +0.21% | 2.24x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LINK/USD | 8.93803 | 62.70 | +0.16% | 1.66x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0591204 | 60.90 | +0.18% | 1.20x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 5 | XBT/USD | 59954.2 | 58.85 | +0.11% | 0.96x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 6 | PEAQ/USD | 0.02429 | 57.17 | +0.29% | 0.98x | MODERATE 59/100 | VERY_HIGH 74/100 | Watch |
| 7 | W/USD | 0.009054 | 57.04 | +0.58% | 2.52x | STRONG 84/100 | HIGH 60/100 | Watch |
| 8 | WLFI/USD | 0.01469 | 54.67 | +0.14% | 0.81x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 9 | XLM/USD | 0.123701 | 52.75 | +0.17% | 0.98x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 10 | SKY/USD | 0.05223 | 49.21 | +0.29% | 0.75x | MODERATE 55/100 | HIGH 67/100 | Watch |
| 11 | LTC/USD | 43.15 | 48.89 | -0.12% | 0.61x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.289877 | 45.52 | +0.10% | 0.81x | WEAK 43/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1669.49 | 63.11 | +0.21% | 2.24x | 46815 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0591734 | 60.22 | +0.18% | 1.20x | 6645 | MODERATE 65/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ETH/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

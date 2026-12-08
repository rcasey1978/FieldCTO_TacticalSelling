# Executive Summary — Schneider Electric, Digital Energy

### Technology market analysis · port count · data layer · wireless · NAM / EMEA / APJC

> Condensed from [`schneider-electric-digital-energy-market-analysis.md`](schneider-electric-digital-energy-market-analysis.md). Company facts are public and cited in the full analysis; all opportunity sizing is **illustrative and parameterized**. OT engagement stays read-only / passive.

## The thesis

Schneider Electric is a **€40.2B** (FY2025) energy-management and automation company whose **Digital Energy** division is the commercial core of its **EcoStruxure** platform. That division is, in effect, a machine for attaching **networked, data-producing, increasingly-wireless devices** to customer sites and to Schneider's own **164 factories + 85 distribution centers** — which is exactly the surface a Cisco + Splunk X-Arch motion is built to serve.

## The three technology vectors

| Vector | What drives it at Schneider | Where Cisco + Splunk attach |
|---|---|---|
| **Port count** (wired) | EPMS/Panel Servers "interrogate devices across the LAN"; digital substations, edge controllers, micro-data-centers, IT/OT convergence in 160+ plants | Catalyst IE industrial switching, Catalyst 9000 campus, IT/OT segmentation, UCS at the edge |
| **Data layer** | EcoStruxure 3-layer stack → the **"Data Cube"** (field + operational + enterprise + third-party data) → AI "Energy Intelligence" | **Splunk** as the data/observability/security **substrate under** EcoStruxure (not an app rival) |
| **Wireless** | 802.15.4/Zigbee sensors, LoRaWAN, Wi-Fi uplinks, **private LTE/5G (CBRS)** in smart factories | Catalyst/Meraki Wi-Fi 6E/7, **Cisco Private 5G**, Ultra-Reliable Wireless Backhaul (CURWB) |

## By theater

- **NAM (~€15.4B — the anchor):** warmest entry. The real **15-year Cisco–Schneider alliance** (EcoStruxure Micro Data Center on Cisco HyperFlex/UCS) already exists, and Schneider runs **live private-wireless pilots** (Lexington KY, Lincoln NE via NTT/Celona CBRS). Lead with data-center edge + private wireless.
- **EMEA (~€11–13B):** **regulation is the wedge** — NIS2, EU Cyber Resilience Act, IEC 62443 — turning secure networking + observability into a board-level resilience story. LoRaWAN most mature; sovereignty pushes on-prem/private.
- **APJC (~€10.5B):** **manufacturing density** — Schneider's Shanghai smart factory runs an on-prem **5G core**; India (SEIL) is electrifying fast. Lead with private 5G + industrial switching; spectrum/licensing varies by country.

## Recommended plays (Field CTO)

1. **Expand the alliance arrow (NAM, now)** — start where trust exists (micro-DC + UCS) and extend with private wireless for OT and a Splunk observability/SecOps layer.
2. **Make regulation the EMEA wedge** — NIS2 / EU CRA / IEC 62443 as a resilience + compliance story, on-prem/sovereign.
3. **Make manufacturing the APJC wedge** — use the Shanghai 5G lighthouse; lead private-5G + CURWB + industrial switching, plus India electrification.
4. **Sell the substrate, not the app** — position Cisco + Splunk underneath the Data Cube to get past Schneider's platform architects without a competitive reflex.
5. **Hold the OT safety boundary** (read-only/passive, human-in-the-loop) as the trust-winner with plant and automation teams.

## Bottom line

The highest-probability entry is the **existing Cisco–Schneider data-center/edge alliance in NAM**, expanded along two new arrows — **private wireless for OT** and a **Splunk-anchored data layer** — then replicated into EMEA (regulation-led) and APJC (manufacturing-led).

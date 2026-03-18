from datetime import UTC, datetime, timedelta


NOW = datetime.now(UTC).replace(microsecond=0)


def iso(minutes_ago: int) -> datetime:
    return NOW - timedelta(minutes=minutes_ago)


STATUS = {
    "risk_level": "high",
    "headline": "High disruption risk across Hormuz corridor as tanker insurers reprice transit exposure",
    "summary": "Naval signaling, elevated insurance premiums, and tighter vessel routing are driving broader pressure across crude, LNG, and strategic mineral supply chains.",
    "confidence": "Moderate confidence based on multi-source market, shipping, and open-source reporting.",
    "last_updated": iso(4),
    "degraded": False,
    "sources": ["market-mock", "maritime-mock", "news-mock"],
}

TICKER = {
    "items": [
        {
            "symbol": "BRENT",
            "label": "Brent Crude",
            "value": "$91.80",
            "change": "+2.8%",
            "direction": "up",
            "context": "War-risk premium expanding",
            "source": "market-mock",
        },
        {
            "symbol": "WTI",
            "label": "WTI",
            "value": "$88.25",
            "change": "+2.2%",
            "direction": "up",
            "context": "Refinery hedge activity",
            "source": "market-mock",
        },
        {
            "symbol": "JKM",
            "label": "LNG JKM",
            "value": "$14.60",
            "change": "+4.1%",
            "direction": "up",
            "context": "Asia winter risk repricing",
            "source": "market-mock",
        },
        {
            "symbol": "BDTI",
            "label": "Dirty Tanker Index",
            "value": "1,462",
            "change": "+6.9%",
            "direction": "up",
            "context": "Longer voyages and slower steaming",
            "source": "shipping-mock",
        },
        {
            "symbol": "AU",
            "label": "Gold",
            "value": "$2,395",
            "change": "+1.0%",
            "direction": "up",
            "context": "Safe-haven demand",
            "source": "market-mock",
        },
        {
            "symbol": "DXY",
            "label": "Dollar Index",
            "value": "104.2",
            "change": "-0.2%",
            "direction": "down",
            "context": "Mixed macro signal",
            "source": "market-mock",
        },
    ],
    "last_updated": iso(2),
}

KPIS = {
    "items": [
        {
            "id": "oil",
            "title": "Oil Stress",
            "value": "$91.8/bbl",
            "delta": "+2.8% d/d",
            "direction": "up",
            "description": "Brent risk premium widens on transit and insurance concerns.",
            "sparkline": [84, 84.6, 85.1, 86.7, 88.5, 89.2, 90.4, 91.8],
            "source": "market-mock",
            "degraded": False,
        },
        {
            "id": "lng",
            "title": "LNG Tightness",
            "value": "$14.6/mmbtu",
            "delta": "+4.1% d/d",
            "direction": "up",
            "description": "Asian LNG benchmarks react to route delay scenarios.",
            "sparkline": [12.1, 12.3, 12.4, 12.9, 13.2, 13.7, 14.1, 14.6],
            "source": "market-mock",
            "degraded": False,
        },
        {
            "id": "shipping",
            "title": "Shipping Friction",
            "value": "37 vessels delayed",
            "delta": "+11 vs 24h",
            "direction": "up",
            "description": "Congestion and rerouting are increasing ballast and waiting times.",
            "sparkline": [18, 19, 20, 24, 23, 28, 31, 37],
            "source": "shipping-mock",
            "degraded": False,
        },
        {
            "id": "sentiment",
            "title": "Risk Sentiment",
            "value": "78 / 100",
            "delta": "+9 pts",
            "direction": "up",
            "description": "Cross-asset stress indicator combining energy, freight, and headlines.",
            "sparkline": [51, 53, 54, 59, 63, 68, 72, 78],
            "source": "internal-mock",
            "degraded": False,
        },
        {
            "id": "minerals",
            "title": "Minerals Exposure",
            "value": "High",
            "delta": "Battery inputs at risk",
            "direction": "up",
            "description": "Gallium, graphite, and copper refiners exposed to shipping delays.",
            "sparkline": [42, 44, 45, 46, 49, 54, 58, 64],
            "source": "minerals-mock",
            "degraded": True,
        },
    ],
    "last_updated": iso(3),
}

MAP_INCIDENTS = {
    "items": [
        {
            "id": "inc-1",
            "title": "Fast-boat harassment report",
            "category": "security",
            "severity": "high",
            "lat": 26.566,
            "lon": 56.250,
            "timestamp": iso(80),
            "description": "Commercial tanker reported shadowing and communications interference near the traffic separation scheme.",
            "source": "maritime-mock",
        },
        {
            "id": "inc-2",
            "title": "Insurance rates widened",
            "category": "shipping",
            "severity": "medium",
            "lat": 25.450,
            "lon": 56.100,
            "timestamp": iso(150),
            "description": "War-risk pricing widened for voyages transiting the strait and Gulf approaches.",
            "source": "shipping-mock",
        },
        {
            "id": "inc-3",
            "title": "Port throughput slowdown",
            "category": "energy",
            "severity": "medium",
            "lat": 25.065,
            "lon": 55.131,
            "timestamp": iso(210),
            "description": "Terminal scheduling buffers increased as operators prepared for routing disruptions.",
            "source": "energy-mock",
        },
    ],
    "last_updated": iso(5),
}

MAP_ROUTES = {
    "items": [
        {
            "id": "route-1",
            "name": "Hormuz Westbound Crude",
            "status": "Constrained",
            "risk_level": "high",
            "volume_label": "17.2m bpd equivalent",
            "coordinates": [[56.510, 26.340], [56.200, 26.250], [55.800, 26.200], [54.900, 26.100]],
            "source": "shipping-mock",
        },
        {
            "id": "route-2",
            "name": "Qatar LNG Eastbound",
            "status": "Delayed",
            "risk_level": "elevated",
            "volume_label": "77 mtpa pathway",
            "coordinates": [[51.540, 25.290], [53.200, 25.500], [55.100, 25.900], [56.500, 26.220]],
            "source": "shipping-mock",
        },
        {
            "id": "route-3",
            "name": "UAE Bypass Export Corridor",
            "status": "Preferred",
            "risk_level": "guarded",
            "volume_label": "Alt route support",
            "coordinates": [[55.050, 24.960], [54.500, 24.600], [53.800, 24.100], [53.100, 23.700]],
            "source": "shipping-mock",
        },
    ],
    "last_updated": iso(6),
}

NEWS = {
    "items": [
        {
            "id": "news-1",
            "title": "War-risk insurance costs jump for tankers transiting Hormuz",
            "summary": "Underwriters widened pricing for large crude carriers, reinforcing a broader energy risk premium.",
            "category": "shipping",
            "published_at": iso(18),
            "source": "NewsWire Mock",
            "region": "Gulf",
            "urgency": "high",
            "url": "https://example.com/straitwatch/insurance",
        },
        {
            "id": "news-2",
            "title": "Asian refiners rebalance crude slates amid Gulf uncertainty",
            "summary": "Buyers increased optionality toward Atlantic barrels as a hedge against transit disruption.",
            "category": "energy",
            "published_at": iso(36),
            "source": "Energy Desk Mock",
            "region": "Asia",
            "urgency": "medium",
            "url": "https://example.com/straitwatch/refiners",
        },
        {
            "id": "news-3",
            "title": "Military signaling intensifies around strategic Gulf transit lanes",
            "summary": "Regional force posture and patrol visibility have increased, pushing higher market sensitivity.",
            "category": "security",
            "published_at": iso(62),
            "source": "Security Brief Mock",
            "region": "Middle East",
            "urgency": "high",
            "url": "https://example.com/straitwatch/signaling",
        },
        {
            "id": "news-4",
            "title": "Battery supply chains watch copper and graphite shipping windows",
            "summary": "Manufacturers flagged potential lead-time risk if vessel queues expand across energy chokepoints.",
            "category": "minerals",
            "published_at": iso(95),
            "source": "Minerals Mock",
            "region": "Global",
            "urgency": "medium",
            "url": "https://example.com/straitwatch/minerals",
        },
        {
            "id": "news-5",
            "title": "FX and freight traders diverge on duration of disruption risk",
            "summary": "Macro desks expect contained spillovers while freight markets price a longer operational reset.",
            "category": "macro",
            "published_at": iso(125),
            "source": "Macro Mock",
            "region": "Global",
            "urgency": "low",
            "url": "https://example.com/straitwatch/macro",
        },
    ],
    "last_updated": iso(7),
}

MOVERS = {
    "items": [
        {
            "id": "move-1",
            "asset": "Brent",
            "label": "Front-month crude",
            "change": "+2.8%",
            "direction": "up",
            "rationale": "Transit and insurance premium now leading price action.",
            "source": "market-mock",
        },
        {
            "id": "move-2",
            "asset": "VLCC Rates",
            "label": "Gulf to Asia",
            "change": "+8.6%",
            "direction": "up",
            "rationale": "Longer waiting times and higher operational risk assumptions.",
            "source": "shipping-mock",
        },
        {
            "id": "move-3",
            "asset": "Gold",
            "label": "Safe haven",
            "change": "+1.0%",
            "direction": "up",
            "rationale": "Hedge demand rose as geopolitical headlines accelerated.",
            "source": "market-mock",
        },
        {
            "id": "move-4",
            "asset": "Airlines",
            "label": "Fuel-sensitive equities",
            "change": "-1.9%",
            "direction": "down",
            "rationale": "Jet fuel price expectations moved higher with crude.",
            "source": "market-mock",
        },
    ],
    "last_updated": iso(2),
}

MINERALS = {
    "items": [
        {
            "id": "min-1",
            "material": "Copper",
            "exposure_score": 74,
            "dependency": "Refined imports and concentrate flows exposed to rerouting.",
            "chokepoint": "Smelter feed timing via Gulf-linked shipping lanes.",
            "watchpoint": "Monitor vessel queue length and charter rates.",
            "source": "minerals-mock",
        },
        {
            "id": "min-2",
            "material": "Graphite",
            "exposure_score": 81,
            "dependency": "Battery anode supply chains remain sensitive to logistics lead times.",
            "chokepoint": "Inventory buffers at downstream processors.",
            "watchpoint": "Watch East Asia replenishment cycles.",
            "source": "minerals-mock",
        },
        {
            "id": "min-3",
            "material": "Gallium",
            "exposure_score": 67,
            "dependency": "Specialty metals supply is thin and reacts sharply to freight delays.",
            "chokepoint": "High-value cargo routing and customs dwell time.",
            "watchpoint": "Check semiconductor procurement revisions.",
            "source": "minerals-mock",
        },
    ],
    "last_updated": iso(11),
}

SOURCES = {
    "items": [
        {
            "id": "market-mock",
            "name": "Market Mock Feed",
            "category": "markets",
            "attribution": "Synthetic market benchmark data for development.",
            "status": "ok",
            "last_updated": iso(2),
            "refresh_interval_seconds": 60,
        },
        {
            "id": "shipping-mock",
            "name": "Shipping Mock Feed",
            "category": "shipping",
            "attribution": "Synthetic vessel, route, and freight indicators for development.",
            "status": "ok",
            "last_updated": iso(5),
            "refresh_interval_seconds": 120,
        },
        {
            "id": "minerals-mock",
            "name": "Minerals Mock Feed",
            "category": "minerals",
            "attribution": "Synthetic supply-chain and critical minerals exposure estimates.",
            "status": "degraded",
            "last_updated": iso(11),
            "refresh_interval_seconds": 300,
        },
        {
            "id": "news-mock",
            "name": "News Mock Feed",
            "category": "news",
            "attribution": "Synthetic editorial intelligence headlines for development.",
            "status": "ok",
            "last_updated": iso(7),
            "refresh_interval_seconds": 90,
        },
    ],
    "last_updated": iso(2),
}

TIMELINE = {
    "items": [
        {
            "id": "tl-1",
            "timestamp": iso(210),
            "title": "Port operators increase scheduling buffers",
            "detail": "Terminal operators adjust windows as security signaling increases.",
            "category": "energy",
        },
        {
            "id": "tl-2",
            "timestamp": iso(150),
            "title": "War-risk pricing widens",
            "detail": "Insurers revise quotes for Gulf transit voyages.",
            "category": "shipping",
        },
        {
            "id": "tl-3",
            "timestamp": iso(80),
            "title": "Harassment report logged",
            "detail": "Commercial vessel reports communications interference near the strait.",
            "category": "security",
        },
    ],
    "last_updated": iso(5),
}


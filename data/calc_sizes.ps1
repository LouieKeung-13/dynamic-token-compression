# Calculate character and token sizes for compression comparison
$raw_json = @"
{
  "query": "TikTok viral phone charger accessories 2026 must have",
  "tookMs": 3363,
  "count": 10,
  "results": [
    {"title": "Best Mobile Accessories for TikTok in 2026: Creator Gear Guide", "url": "buyzivo.com", "snippet": "This guide covers the best mobile accessories for TikTok in 2026, including microphones, tripods, gimbals, lights, power banks, remote controls, and smartphone rigs. Best for: TikTok creators, vloggers, influencers. Main recommendation: Start with a stable tripod, a reliable wireless microphone, and a compact LED light."},
    {"title": "9 Must-Have Phone Accessories for 2026 — GHOSTEK", "url": "ghostek.com", "snippet": "Apple's MagSafe system and the wider Qi2 standard both use magnets to improve alignment, and Qi2 adds easier placement plus up to 15W charging on certified gear! Magnetic wallet or a car mount would do loads more for you if you use your phone for navigation and quick errands."},
    {"title": "The viral 7-in-1 fast charger is FINALLY back in stock on TikTok Shop", "url": "instagram.com", "snippet": "2025 car mounts can only hold your phone, and 2026 car mounts can hold your phone and it could also charge your phone. You can stick it on your dashboard."},
    {"title": "The Best Apple Charging Accessories of 2026 (So Far) - 9to5Mac", "url": "youtube.com", "snippet": "Sharge 170W Hyper Tower, SolidSafe Air 5k, Aulumu M10, Kuxiu D5 Qi2 charging station. Ultra-thin MagSafe battery pack, powerful travel charger, premium 3-in-1 charging station, high-capacity power bank for MacBook and iPhone."},
    {"title": "Phone Chargers - TikTok Discover", "url": "tiktok.com", "snippet": "Explore top designs and gifts. 56.3K Likes, 139 Comments. Fast charger, long lasting battery, Infinix Hot 70."},
    {"title": "Why I Buy 10 of These a Year — Phone Accessory Must-Have", "url": "tiktok.com/@smalltownbeautybytess", "snippet": "For moms juggling errands, kids, and calls, a small accessory can take a beating - whether it is a charging cable, grip, case bumper, screen protector."},
    {"title": "14 Best Phone Accessories for TikTok: Ring Lights, Mics, Tripods", "url": "rollingstone.com", "snippet": "Rolling Stone guide on best phone accessories for TikTok. Ring lights and sound upgrades can have the biggest impact on how your video looks."},
    {"title": "Fast Phone Chargers & Car Accessories | TikTok", "url": "tiktok.com/@jackie.collection", "snippet": "Get rid of messy cables. One-device solutions. Fast phone chargers and car accessories."},
    {"title": "How to Choose Trending Tech Accessories in 2026 — A Practical Guide", "url": "alibaba.com", "snippet": "Consumer electronics accessories have shifted toward three priorities: energy autonomy (solar-powered devices), context-aware convenience, and low-friction integration. Solar bike computer, doorbell camera with local storage."},
    {"title": "Viral TikTok Jump Starter with Power Bank", "url": "reddit.com/r/askcarguys", "snippet": "Portable car jump starter that also has an air compressor and power bank. FYP dominated by this one product."}
  ]
}
"@

$rawChars = $raw_json.Length
$rawTokens = [math]::Ceiling($rawChars / 4)

# Estimate summarization (~1800 chars)
$summaryChars = 1850
$summaryTokens = [math]::Ceiling($summaryChars / 4)

# Structured table estimate
$structChars = 2200
$structTokens = [math]::Ceiling($structChars / 4)

# Truncation 30%
$truncChars = [math]::Ceiling($rawChars * 0.30)
$truncTokens = [math]::Ceiling($truncChars / 4)

# Hybrid
$hybridChars = 2500
$hybridTokens = [math]::Ceiling($hybridChars / 4)

Write-Host "=== Size Estimates ==="
Write-Host "Raw: ${rawChars} chars, ${rawTokens} tokens"
Write-Host "Summary: ${summaryChars} chars, ${summaryTokens} tokens"
Write-Host "Structured: ${structChars} chars, ${structTokens} tokens"
Write-Host "Truncation 30%: ${truncChars} chars, ${truncTokens} tokens"
Write-Host "Hybrid: ${hybridChars} chars, ${hybridTokens} tokens"

# Ratios
Write-Host ""
Write-Host "=== Compression Ratios ==="
Write-Host "Summary ratio: $(('{0:N1}' -f ($rawChars / $summaryChars))):1"
Write-Host "Structured ratio: $(('{0:N1}' -f ($rawChars / $structChars))):1"
Write-Host "Truncation ratio: $(('{0:N1}' -f ($rawChars / $truncChars))):1"
Write-Host "Hybrid ratio: $(('{0:N1}' -f ($rawChars / $hybridChars))):1"

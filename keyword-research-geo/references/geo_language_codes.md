# Geographic and Language Codes Reference

Reference codes for targeting keywords by location and language in Google Ads API.

## Common Language Codes

Use these codes for the `language` parameter in keyword research requests.

| Language | Code | Constant ID |
|:---------|:-----|:------------|
| English | en | 1000 |
| Chinese (Simplified) | zh | 1017 |
| Chinese (Traditional) | zh-TW | 1018 |
| Japanese | ja | 1005 |
| Korean | ko | 1012 |
| Spanish | es | 1003 |
| French | fr | 1002 |
| German | de | 1001 |
| Italian | it | 1004 |
| Portuguese | pt | 1014 |
| Russian | ru | 1031 |
| Arabic | ar | 1019 |

**Format for API**: Use constant ID (e.g., `languageConstants/1000` for English)

## Common Geographic Target Constants

Use these codes for the `location` parameter in keyword research requests.

### Major Countries

| Country | Geo Target Constant ID |
|:--------|:----------------------|
| United States | 2840 |
| China | 2156 |
| Japan | 2392 |
| United Kingdom | 2826 |
| Germany | 2276 |
| France | 2250 |
| Canada | 2124 |
| Australia | 2036 |
| India | 2356 |
| Brazil | 2076 |
| South Korea | 2410 |
| Singapore | 2702 |
| Hong Kong | 2344 |
| Taiwan | 2158 |

### Major Cities (China)

| City | Geo Target Constant ID |
|:-----|:----------------------|
| Beijing | 1007768 |
| Shanghai | 1007765 |
| Guangzhou | 1007766 |
| Shenzhen | 1007767 |
| Chengdu | 1007769 |
| Hangzhou | 1007770 |

### Major Cities (Global)

| City | Geo Target Constant ID |
|:-----|:----------------------|
| New York, NY | 1023191 |
| Los Angeles, CA | 1023768 |
| London, UK | 1006886 |
| Tokyo, Japan | 1009309 |
| Singapore | 1010073 |

**Format for API**: Use constant ID directly (e.g., `geoTargetConstants/2156` for China)

## How to Find More Codes

### Method 1: Use Google Ads API

```python
from google.ads.googleads.client import GoogleAdsClient

client = GoogleAdsClient.load_from_storage("google-ads.yaml")
gtc_service = client.get_service("GeoTargetConstantService")

# Search for a location
request = client.get_type("SuggestGeoTargetConstantsRequest")
request.locale = "en"
request.country_code = "US"
request.location_names.names.append("San Francisco")

response = gtc_service.suggest_geo_target_constants(request=request)

for suggestion in response.geo_target_constant_suggestions:
    geo_target_constant = suggestion.geo_target_constant
    print(f"{geo_target_constant.name}: {geo_target_constant.id}")
```

### Method 2: Use Official Reference

- **Language codes**: https://developers.google.com/google-ads/api/data/codes-formats#languages
- **Geographic codes**: https://developers.google.com/google-ads/api/data/geotargets

## Usage Examples

### Example 1: Target Chinese users in China

```python
request.language = "languageConstants/1017"  # Chinese (Simplified)
request.geo_target_constants.append("geoTargetConstants/2156")  # China
```

### Example 2: Target English users in multiple countries

```python
request.language = "languageConstants/1000"  # English
request.geo_target_constants.extend([
    "geoTargetConstants/2840",  # United States
    "geoTargetConstants/2826",  # United Kingdom
    "geoTargetConstants/2124",  # Canada
])
```

### Example 3: Target specific city

```python
request.language = "languageConstants/1000"  # English
request.geo_target_constants.append("geoTargetConstants/1023191")  # New York
```

## Best Practices

1. **Match language to location**: Use Chinese for China targeting, English for US/UK targeting
2. **Start broad, then narrow**: Begin with country-level targeting, then drill down to cities
3. **Consider multiple languages**: For international campaigns, run separate queries per language
4. **Validate codes**: Always verify codes using the official API before production use

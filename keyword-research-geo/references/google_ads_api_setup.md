# Google Ads API Setup Guide

Complete guide for setting up Google Ads API access to extract keyword search volume data.

## Step 1: Create Google Ads Account

1. Go to https://ads.google.com
2. Sign in with your Google account
3. Create a new Google Ads account (no payment required for API access)
4. Complete the basic setup (skip campaign creation)

## Step 2: Apply for Developer Token

1. Go to Google Ads account: **Tools & Settings** → **Setup** → **API Center**
2. Click **Apply for API access**
3. Fill out the application form:
   - **Application type**: Select "Test" for initial setup
   - **Purpose**: Describe your use case (e.g., "Keyword research for SEO/GEO analytics")
4. Submit application

**Note**: Test access is approved immediately. Standard access requires review (1-2 business days).

## Step 3: Create OAuth2 Credentials

1. Go to Google Cloud Console: https://console.cloud.google.com
2. Create a new project or select existing project
3. Enable Google Ads API:
   - Go to **APIs & Services** → **Library**
   - Search for "Google Ads API"
   - Click **Enable**
4. Create OAuth2 credentials:
   - Go to **APIs & Services** → **Credentials**
   - Click **Create Credentials** → **OAuth client ID**
   - Application type: **Desktop app**
   - Name: "Keyword Research Tool"
   - Click **Create**
5. Download the JSON file (contains `client_id` and `client_secret`)

## Step 4: Generate Refresh Token

Use the official Google Ads Python library to generate a refresh token:

```bash
# Install library
pip install google-ads

# Run authentication helper
python -m google.ads.googleads.oauth2.generate_refresh_token \
  --client_id YOUR_CLIENT_ID \
  --client_secret YOUR_CLIENT_SECRET
```

This will:
1. Open a browser for OAuth consent
2. Ask you to authorize the application
3. Return a `refresh_token`

**Save this token securely** - it allows API access without repeated logins.

## Step 5: Create Configuration File

Create `google-ads.yaml` in your project directory:

```yaml
# Required fields
developer_token: YOUR_DEVELOPER_TOKEN
client_id: YOUR_CLIENT_ID
client_secret: YOUR_CLIENT_SECRET
refresh_token: YOUR_REFRESH_TOKEN

# Optional: Specify default customer ID
login_customer_id: YOUR_LOGIN_CUSTOMER_ID

# Optional: API version (defaults to latest)
# api_version: v18

# Optional: Logging configuration
logging:
  version: 1
  disable_existing_loggers: False
  formatters:
    default_fmt:
      format: '[%(asctime)s - %(levelname)s] %(message).5000s'
      datefmt: '%Y-%m-%d %H:%M:%S'
  handlers:
    default_handler:
      class: logging.StreamHandler
      formatter: default_fmt
  loggers:
    '':
      handlers: [default_handler]
      level: INFO
```

## Step 6: Find Your Customer ID

1. Log in to Google Ads: https://ads.google.com
2. Look at the top right corner - your customer ID is displayed (format: 123-456-7890)
3. Remove dashes for API usage: `1234567890`

**Note**: If you manage multiple accounts, use the Manager Account (MCC) ID as `login_customer_id` and specify individual customer IDs in API requests.

## Step 7: Test Your Setup

Test the configuration with a simple script:

```python
from google.ads.googleads.client import GoogleAdsClient

# Load configuration
client = GoogleAdsClient.load_from_storage("google-ads.yaml")

# Test connection
customer_id = "YOUR_CUSTOMER_ID"
ga_service = client.get_service("GoogleAdsService")

query = """
    SELECT
      customer.id,
      customer.descriptive_name
    FROM customer
    LIMIT 1
"""

response = ga_service.search(customer_id=customer_id, query=query)
for row in response:
    print(f"Customer ID: {row.customer.id}")
    print(f"Account Name: {row.customer.descriptive_name}")
    print("✅ API connection successful!")
```

## Troubleshooting

### Error: "DEVELOPER_TOKEN_NOT_APPROVED"

**Cause**: Your developer token is still pending approval or in test mode.

**Solution**:
- For test mode: You can only access accounts you own
- For production: Apply for standard access in API Center

### Error: "CUSTOMER_NOT_ENABLED"

**Cause**: The customer account doesn't have API access enabled.

**Solution**:
1. Log in to the Google Ads account
2. Go to **Tools & Settings** → **Setup** → **API Center**
3. Enable API access

### Error: "INVALID_CUSTOMER_ID"

**Cause**: Customer ID format is incorrect.

**Solution**:
- Remove dashes from customer ID: `123-456-7890` → `1234567890`
- Ensure you're using the correct customer ID (not manager account ID)

### Error: "AUTHENTICATION_ERROR"

**Cause**: OAuth2 credentials are invalid or expired.

**Solution**:
- Regenerate refresh token using the authentication helper
- Verify `client_id` and `client_secret` are correct
- Check that the OAuth consent screen is configured correctly

## API Quotas and Limits

### Free Tier Limits

- **Basic access**: 15,000 operations per day
- **Standard access**: Higher limits (varies by account)

### Rate Limiting

- Maximum 1 request per second per account
- Use batch operations for bulk keyword research

### Best Practices

1. **Cache results**: Store keyword volume data to avoid repeated API calls
2. **Batch requests**: Group keywords into batches of 100-500
3. **Use test mode**: Test your scripts with test developer token before production
4. **Monitor quota**: Track API usage in Google Ads API Center

## Security Best Practices

1. **Never commit credentials**: Add `google-ads.yaml` to `.gitignore`
2. **Use environment variables**: Store sensitive data in environment variables
3. **Rotate tokens**: Regenerate refresh tokens periodically
4. **Restrict access**: Use service accounts with minimal permissions for production

## Additional Resources

- Official Documentation: https://developers.google.com/google-ads/api/docs/start
- Python Client Library: https://github.com/googleads/google-ads-python
- API Reference: https://developers.google.com/google-ads/api/reference/rpc/latest
- Community Forum: https://groups.google.com/g/adwords-api

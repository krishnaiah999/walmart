# Walmart Product Scraper

A professional, production-ready scraper for Walmart's GraphQL Search API with advanced features and modern Python best practices.

## 🚀 Features

- **Comprehensive Field Extraction**: Extracts **ALL maximum possible fields** from Walmart API responses (100+ fields per product)
- **Type Safety**: Full type hints with Pydantic models for validation
- **Anti-Bot Protection**: Uses `curl_cffi` for browser impersonation
- **Automatic Retry**: Exponential backoff retry logic with manual retry implementation
- **Professional Logging**: Structured logging with `loguru` (fallback to standard logging)
- **Error Handling**: Custom exceptions and comprehensive error handling
- **Multiple Output Formats**: JSON (full nested structure) and CSV (flattened for compatibility)
- **Configuration Management**: Type-safe configuration with Pydantic
- **CLI Support**: Command-line interface for easy usage
- **Structured Code**: Clean OOP design with separation of concerns
- **Smart Flattening**: Automatically flattens nested structures for CSV export

## 📦 Advanced Libraries Used

1. **curl-cffi**: Modern HTTP client with browser fingerprinting bypass
2. **pydantic**: Data validation and settings management
3. **loguru**: Advanced logging with better formatting
4. **tenacity**: Retry decorators with exponential backoff
5. **pandas**: Optional - for CSV export capabilities

## 🛠️ Installation

```bash
pip install -r requirements.txt
```

## 📖 Usage

### Basic Usage (Python Script)

```python
from products_scraping import WalmartProductScraper

# Initialize scraper
scraper = WalmartProductScraper()

# Search for products
results = scraper.scrape(
    query="wireless headphones",
    page=1,
    save_results=True
)

print(f"Found {results['total_products']} products")
```

### CLI Usage

```bash
# Basic search
python products_scraping.py "wireless headphones"

# With page number
python products_scraping.py "wireless headphones" -p 2

# Custom output directory
python products_scraping.py "laptops" --output-dir ./results

# Save as CSV
python products_scraping.py "smartphones" --save-csv

# Don't save files
python products_scraping.py "tablets" --no-save
```

### Advanced Usage

```python
from products_scraping import WalmartProductScraper, ScraperConfig, SearchQueryParams
from pathlib import Path

# Custom configuration
config = ScraperConfig(
    output_dir=Path("./custom_output"),
    timeout=60,
    max_retries=5,
    save_json=True,
    save_csv=True
)

scraper = WalmartProductScraper(config=config)

# Advanced search parameters
search_params = SearchQueryParams(
    query="wireless headphones",
    page=1,
    sort="price_low",
    page_size=40,
    min_price="10",
    max_price="200"
)

# Perform search
response_data = scraper.search(search_params)

# Extract products
products = scraper.extract_products(response_data)

# Products include ALL available fields:
# - Core identifiers: usItemId, itemId, productId, sku, upc, gtin, modelNumber
# - Product info: name, description, brand, manufacturer
# - Pricing: price, listPrice, savingsAmount, savingsPercent, rollback, clearance
# - Ratings: averageRating, numberOfReviews, ratingDistribution
# - Images: imageUrl, thumbnailUrl, largeImageUrl, imageInfo (array)
# - URLs: canonicalUrl, shareUrl, mobileUrl
# - Seller: sellerName, sellerId, isMarketplace, isWalmart
# - Availability: availabilityStatus, inStock, stockLevel, availableQuantity
# - Fulfillment: shippingAvailable, pickupAvailable, freeShipping, estimatedDeliveryDays
# - Variants: variantCriteria, hasVariants, variantCount
# - Badges: badges, offers, promotions
# - Categories: categoryId, categoryName, categoryPath, department
# - Specifications: specifications, attributes, features
# - Dimensions: length, width, height, weight
# - Bundle: isBundle, bundleInfo
# - Related: relatedItemIds, frequentlyBoughtTogether, similarItems
# - Flags: isNew, isBestSeller, isFeatured, isSponsored, isTwoDayShipping
# - Timestamps: releaseDate, lastUpdated, createdAt
# - Additional: any other fields available in the API response

# See EXTRACTED_FIELDS.md for complete field documentation
```

## 📁 Output Structure

Results are saved to the `output/` directory (configurable):

```
output/
├── walmart_wireless_headphones_page1_20250102_143022.json
├── walmart_wireless_headphones_page1_20250102_143022.csv
└── ...
```

### JSON Output Format

```json
{
  "metadata": {
    "query": "wireless headphones",
    "page": 1,
    "timestamp": "20250102_143022",
    "total_products": 40
  },
  "raw_response": { ... },
  "products": [
    {
      "usItemId": "123456789",
      "itemId": "123456789",
      "productId": "123456789",
      "name": "Wireless Bluetooth Headphones",
      "productName": "Wireless Bluetooth Headphones",
      "brand": "Brand Name",
      "manufacturer": "Manufacturer Name",
      "price": 29.99,
      "currency": "USD",
      "displayPrice": "$29.99",
      "listPrice": 39.99,
      "listDisplayPrice": "$39.99",
      "savingsAmount": 10.00,
      "savingsPercent": 25.0,
      "rollback": true,
      "averageRating": 4.5,
      "numberOfReviews": 1234,
      "ratingDistribution": { "5": 800, "4": 300, "3": 100, "2": 25, "1": 9 },
      "imageUrl": "https://...",
      "thumbnailUrl": "https://...",
      "largeImageUrl": "https://...",
      "images": ["https://...", "https://..."],
      "canonicalUrl": "https://www.walmart.com/ip/...",
      "sellerName": "Walmart",
      "isWalmart": true,
      "isMarketplace": false,
      "availabilityStatus": "IN_STOCK",
      "inStock": true,
      "stockLevel": "HIGH",
      "shippingAvailable": true,
      "pickupAvailable": true,
      "freeShipping": true,
      "estimatedDeliveryDays": 2,
      "hasVariants": false,
      "variantCount": 0,
      "badges": [{ "badgeType": "ROLLBACK", "badgeText": "Rollback" }],
      "categoryId": "3944",
      "categoryName": "Electronics",
      "categoryPath": ["Electronics", "Audio", "Headphones"],
      "department": "Electronics",
      "specifications": [...],
      "attributes": {...},
      "features": ["Wireless", "Bluetooth 5.0", "Noise Cancelling"],
      "length": 8.5,
      "width": 7.2,
      "height": 3.1,
      "weight": 0.45,
      "isNew": false,
      "isBestSeller": true,
      "isFeatured": false,
      "additionalData": { ... }
    }
  ]
}
```

**Note**: The JSON output includes ALL available fields (100+ fields per product). See `EXTRACTED_FIELDS.md` for complete documentation of all extracted fields.

## 🔧 Configuration

### ScraperConfig Options

- `base_url`: Walmart GraphQL endpoint (default: provided)
- `timeout`: Request timeout in seconds (default: 30)
- `max_retries`: Maximum retry attempts (default: 3)
- `retry_backoff`: Exponential backoff multiplier (default: 1.5)
- `user_agent`: User agent string
- `output_dir`: Output directory for results (default: `./output`)
- `save_json`: Save results as JSON (default: True)
- `save_csv`: Save results as CSV (default: False)

### SearchQueryParams Options

- `query`: Search query string (required)
- `page`: Page number, 1-indexed (default: 1)
- `sort`: Sort order (default: "best_match")
- `page_size`: Results per page, max 40 (default: 40)
- `cat_id`: Category ID filter (optional)
- `facet`: Facet filter (optional)
- `min_price`: Minimum price filter (optional)
- `max_price`: Maximum price filter (optional)

## 🐛 Error Handling

The scraper includes comprehensive error handling:

- **APIError**: Raised when API returns error responses
- **RateLimitError**: Raised when rate limited (automatically retries)
- **ScraperException**: Base exception for other scraper errors

All errors are logged with `loguru` for debugging.

## 📝 Logging

Logs are saved to `walmart_scraper.log` and also printed to console:

- **INFO**: General information and progress
- **SUCCESS**: Successful operations
- **WARNING**: Non-critical issues
- **ERROR**: Errors and failures
- **DEBUG**: Detailed debugging information

## 🔄 Retry Logic

The scraper automatically retries failed requests with exponential backoff:
- Initial wait: 2 seconds
- Multiplier: 1.5x
- Maximum wait: 10 seconds
- Maximum attempts: 3

## ✨ Improvements Over Original Code

1. **Comprehensive Field Extraction**: Extracts **ALL maximum possible fields** (100+ fields) instead of just 11 basic fields
2. **Type Safety**: Full type hints with comprehensive Pydantic models for validation
3. **Error Handling**: Custom exceptions and comprehensive error handling
4. **Retry Logic**: Automatic retry with exponential backoff (manual implementation for reliability)
5. **Logging**: Professional structured logging with `loguru` (graceful fallback to standard logging)
6. **Configuration**: Type-safe configuration management with Pydantic
7. **Code Organization**: Clean OOP design with separation of concerns
8. **Anti-Bot**: Uses `curl_cffi` for better anti-bot bypass with graceful fallback
9. **Data Extraction**: Comprehensive extraction from multiple response structures (itemStacks, items, products)
10. **Smart Flattening**: Automatically flattens nested structures for CSV export while preserving full structure in JSON
11. **Multiple Formats**: JSON (full structure) and CSV (flattened) export options
12. **CLI Support**: Command-line interface for easy usage
13. **Documentation**: Comprehensive docstrings, type hints, and field documentation
14. **Maintainability**: Modular, extensible code structure with helper methods
15. **Resilience**: Handles missing fields gracefully and extracts fallback data when primary extraction fails

## 📄 License

This is a professional refactoring example. Use responsibly and in accordance with Walmart's Terms of Service.

## 🤝 Contributing

This is a refactored professional version. Feel free to extend with additional features:
- Rate limiting
- Proxy rotation
- Database storage
- Async/await support
- Webhook notifications
- etc.

